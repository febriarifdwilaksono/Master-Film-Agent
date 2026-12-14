#!/usr/bin/env python3
"""Offline manifest checks. Never submits jobs, uploads media or charges an account."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

STATUS = {'planned','ready','submitting','submission_unknown','submitted','processing','succeeded','failed','canceled','blocked'}
EXPOSED = {'submitting','submission_unknown','submitted','processing','succeeded','failed','canceled'}
ACTIVE = {'submitting','submission_unknown','submitted','processing'}
QA = {'pending','PASS','REPAIR','RETAKE','BLOCKED'}
MODES = {'PLAN','SAMPLE','PRODUCTION','RESUME','REVISION'}


def load(path):
    with Path(path).open(encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data,dict):
        raise ValueError('manifest must be a JSON object')
    return data


def emit(data):
    print(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False))


def money(value):
    if value is None or isinstance(value,bool):
        raise ValueError('money must be numeric and nonnegative')
    try:
        number=Decimal(str(value))
    except InvalidOperation as e:
        raise ValueError('invalid money') from e
    if not number.is_finite() or number<0:
        raise ValueError('money must be finite and nonnegative')
    return number


def index(items,label,errors):
    result={}
    if not isinstance(items,list):
        errors.append(f'{label} must be a list')
        return result
    for row in items:
        if not isinstance(row,dict) or not isinstance(row.get('id'),str) or not row['id']:
            errors.append(f'{label}: item without nonempty string id')
            continue
        if row['id'] in result:
            errors.append(f'{label}: duplicate id {row["id"]}')
        result[row['id']]=row
    return result


def cost(data):
    b=data.get('budget',{})
    if not isinstance(b,dict):
        raise ValueError('invalid budget')
    actual=Decimal(0); provisional=Decimal(0); unknown=[]; planned=Decimal(0)
    for a in data.get('attempts',[]):
        aid=a.get('id','?'); status=a.get('status')
        # An actual charge supersedes estimated exposure. Failed/canceled is not assumed free.
        if a.get('actual_cost') is not None:
            actual+=money(a['actual_cost'])
        elif status in EXPOSED or (status=='blocked' and a.get('job_id')):
            if a.get('estimated_cost') is None:
                unknown.append(aid)
            else:
                provisional+=money(a['estimated_cost'])
        elif status in {'ready','planned'} and a.get('estimated_cost') is not None:
            planned+=money(a['estimated_cost'])
    reserve=money(b.get('reserved_amount',0))
    limit=None if b.get('limit') is None else money(b['limit'])
    exposure=actual+provisional+reserve
    return {'currency':b.get('currency'),'actual_known':str(actual),'unreconciled_estimate':str(provisional),'unknown_cost_attempts':unknown,'unused_reserve':str(reserve),'conservative_exposure':str(exposure),'additional_planned_estimates':str(planned),'limit':None if limit is None else str(limit),'headroom':None if limit is None or unknown else str(limit-exposure),'budget_allows_more':bool(b.get('approved') is True and limit is not None and exposure<limit and not unknown and b.get('price_verified_at')),'note':'Estimated exposure is not an invoice. All amounts must use the manifest currency. Check cost of each next job before submit.'}


def validate(d):
    errors=[]; warnings=[]
    project=d.get('project',{})
    if not isinstance(project,dict):
        return ['project must be an object'],warnings
    if d.get('schema_version')!=1: errors.append('schema_version must be 1')
    if type(d.get('revision')) is not int or d['revision']<0: errors.append('revision must be a nonnegative integer')
    if project.get('mode') not in MODES: errors.append('unknown project mode')
    for field in ('fps','total_frames','target_width','target_height'):
        if type(project.get(field)) is not int or project[field]<=0: errors.append(f'project.{field} must be a positive integer')
    assets=index(d.get('assets'),'assets',errors)
    shots=index(d.get('shots'),'shots',errors)
    cues=index(d.get('voice_cues'),'voice_cues',errors)
    attempts=index(d.get('attempts'),'attempts',errors)
    for aid,a in assets.items():
        if a.get('verified') is True and not (a.get('path') or a.get('uri')): errors.append(f'{aid}: verified asset missing path/URI')
        if not isinstance(a.get('approved_destinations',[]),list): errors.append(f'{aid}: approved_destinations must be a list')
    pos=0; seen=set()
    for sid,s in shots.items():
        start,end=s.get('start_frame'),s.get('end_frame_exclusive')
        if type(start) is not int or type(end) is not int or start<0 or end<=start:
            errors.append(f'{sid}: invalid frame interval')
        else:
            if start!=pos: errors.append(f'{sid}: timeline gap/overlap; expected start {pos}, got {start}')
            pos=end
        pred=s.get('predecessor_id')
        if pred is not None and pred not in seen: errors.append(f'{sid}: predecessor must be an earlier shot')
        seen.add(sid)
        for aid in s.get('reference_asset_ids',[]):
            if aid not in assets: errors.append(f'{sid}: unknown reference {aid}')
        for cid in s.get('dialogue_cue_ids',[]):
            if cid not in cues: errors.append(f'{sid}: unknown cue {cid}')
        sel=s.get('selected_attempt_id')
        if sel is not None:
            a=attempts.get(sel,{})
            if a.get('shot_id')!=sid or a.get('status')!='succeeded' or a.get('qa_verdict')!='PASS' or not a.get('qa_evidence'):
                errors.append(f'{sid}: selected attempt must belong to shot, succeed and have QA PASS evidence')
            out=assets.get(a.get('output_asset_id'),{})
            if not out.get('verified'): errors.append(f'{sid}: selected attempt output not verified')
    if shots and pos!=project.get('total_frames'): errors.append(f'timeline ends at {pos}, expected {project.get("total_frames")}')
    if not shots: warnings.append('No shot plan yet; do not render or deliver.')
    total=project.get('total_frames',0)
    for cid,c in cues.items():
        a,b=c.get('start_frame'),c.get('end_frame_exclusive')
        if type(a) is not int or type(b) is not int or a<0 or b<=a or (type(total) is int and b>total): errors.append(f'{cid}: invalid cue interval')
        ref=c.get('master_asset_id')
        if ref is not None and ref not in assets: errors.append(f'{cid}: unknown master asset {ref}')
    jobs=set(); fingerprints={}; attempt_numbers=set()
    for aid,a in attempts.items():
        sid=a.get('shot_id'); status=a.get('status'); qa=a.get('qa_verdict'); job=a.get('job_id')
        if sid not in shots: errors.append(f'{aid}: unknown shot {sid}')
        n=a.get('number')
        if type(n) is not int or n<1: errors.append(f'{aid}: invalid attempt number')
        elif (sid,n) in attempt_numbers: errors.append(f'{aid}: duplicate attempt number for shot')
        attempt_numbers.add((sid,n))
        if status not in STATUS: errors.append(f'{aid}: unknown status {status}')
        if qa not in QA: errors.append(f'{aid}: unknown QA verdict {qa}')
        if status in {'submitted','processing','succeeded'} and not job: errors.append(f'{aid}: missing provider job ID')
        if job:
            key=(a.get('provider'),job)
            if key in jobs: errors.append(f'{aid}: duplicate provider job ID')
            jobs.add(key)
        if status in EXPOSED and not a.get('input_fingerprint'): errors.append(f'{aid}: missing input fingerprint')
        if status in ACTIVE:
            key=(sid,a.get('input_fingerprint'))
            if key in fingerprints: errors.append(f'{aid}: duplicate unresolved input also in {fingerprints[key]}')
            fingerprints[key]=aid
        if qa=='PASS' and (status!='succeeded' or not a.get('qa_evidence')): errors.append(f'{aid}: PASS without success and evidence')
        if a.get('output_asset_id') is not None and a['output_asset_id'] not in assets: errors.append(f'{aid}: missing output asset')
        if status=='submission_unknown': warnings.append(f'{aid}: reconcile unknown submission; never auto-retry')
    try:
        c=cost(d)
        if not c['currency']: errors.append('budget.currency required')
        if c['unknown_cost_attempts']: warnings.append('Unpriced attempts: '+', '.join(c['unknown_cost_attempts']))
        if c['headroom'] is not None and Decimal(c['headroom'])<0: errors.append('budget exposure exceeds limit')
    except (ValueError,TypeError,KeyError,AttributeError) as e:
        errors.append(f'budget error: {e}')
    delivery=d.get('delivery',{})
    if not isinstance(delivery,dict): errors.append('delivery must be object')
    elif delivery.get('status')=='delivered':
        if not shots or any(not s.get('selected_attempt_id') for s in shots.values()): errors.append('delivery: missing selected shots')
        if delivery.get('access_verified') is not True or not delivery.get('evidence'): errors.append('delivery: no access evidence')
        if not assets.get(delivery.get('artifact_asset_id'),{}).get('verified'): errors.append('delivery: final asset not verified')
    return errors,warnings


def status(d):
    errs,warns=validate(d)
    if errs: return {'valid':False,'errors':errs,'warnings':warns}
    attempts={a['id']:a for a in d['attempts']}; assets={a['id']:a for a in d['assets']}; shots={s['id']:s for s in d['shots']}
    accepted=[]; ready=[]; waiting=[]; unresolved=[]
    for sid,s in shots.items():
        a=attempts.get(s.get('selected_attempt_id'),{})
        if a.get('status')=='succeeded' and a.get('qa_verdict')=='PASS' and assets.get(a.get('output_asset_id'),{}).get('verified'):
            accepted.append(sid)
    for sid,s in shots.items():
        if sid in accepted: continue
        active=[a for a in attempts.values() if a.get('shot_id')==sid and a['status'] in ACTIVE]
        if active: unresolved.extend(a['id'] for a in active); continue
        pending=[a for a in attempts.values() if a.get('shot_id')==sid and a['status']=='succeeded' and a.get('qa_verdict') in {'pending','REPAIR','PASS'}]
        if pending: waiting.append({'shot':sid,'reason':'QC or selection pending'}); continue
        refs=s.get('reference_asset_ids',[])
        if not refs or any(not assets.get(x,{}).get('verified') for x in refs): waiting.append({'shot':sid,'reason':'references missing/unverified'}); continue
        if s.get('predecessor_id') and s['predecessor_id'] not in accepted: waiting.append({'shot':sid,'reason':'predecessor not accepted'}); continue
        if any(not assets.get(next((c.get('master_asset_id') for c in d['voice_cues'] if c['id']==cid),None),{}).get('verified') for cid in s.get('dialogue_cue_ids',[])):
            waiting.append({'shot':sid,'reason':'voice masters missing/unverified'}); continue
        ready.append(sid)
    return {'valid':True,'shot_count':len(shots),'accepted':accepted,'input_ready_candidates':ready,'unresolved_attempts':unresolved,'waiting':waiting,'budget':cost(d),'warnings':warns,'note':'Candidate readiness is not permission to submit: check provider/schema, exact input, destination authorization, cost and current approvals.'}


def init(args):
    root=Path(args.project_dir); dest=root/'production.json'
    if dest.exists(): raise ValueError(f'{dest} already exists; resume instead')
    if min(args.seconds,args.fps,args.width,args.height)<=0: raise ValueError('dimensions, fps and seconds must be positive')
    d=load(Path(__file__).resolve().parents[1]/'assets/production.template.json')
    d['project'].update(id=root.name,title=args.title,total_frames=args.seconds*args.fps,fps=args.fps,target_width=args.width,target_height=args.height)
    root.mkdir(parents=True,exist_ok=True)
    for name in ('prompts','references','audio','receipts','takes','qa','edit','exports'):(root/name).mkdir(exist_ok=True)
    # Exclusive creation prevents accidentally overwriting an existing production.
    with dest.open('x',encoding='utf-8') as f: json.dump(d,f,indent=2,ensure_ascii=False); f.write('\n')
    emit({'created':str(dest),'total_frames':d['project']['total_frames'],'mode':'PLAN'})


def probe(path):
    p=Path(path)
    if not p.is_file() or p.stat().st_size<=0: raise ValueError('local media file missing or empty')
    ff=shutil.which('ffprobe')
    if not ff: raise ValueError('ffprobe not installed')
    proc=subprocess.run([ff,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(p.resolve())],capture_output=True,text=True,check=True)
    d=json.loads(proc.stdout)
    digest=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): digest.update(chunk)
    emit({'path':str(p),'size_bytes':p.stat().st_size,'sha256':digest.hexdigest(),'ffprobe':d,'note':'Technical probe only, not visual QC or delivery access verification.'})


def main():
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('init');p.add_argument('project_dir');p.add_argument('--title',required=True);p.add_argument('--seconds',type=int,default=300);p.add_argument('--fps',type=int,default=24);p.add_argument('--width',type=int,default=1920);p.add_argument('--height',type=int,default=1080)
    for cmd in ('validate','status','cost','fingerprint','probe'):
        p=sub.add_parser(cmd);p.add_argument('path')
    a=parser.parse_args()
    try:
        if a.cmd=='init':init(a)
        elif a.cmd=='probe':probe(a.path)
        elif a.cmd=='fingerprint':
            d=load(a.path);emit({'sha256':hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest(),'note':'Local fingerprint; not provider idempotency.'})
        else:
            d=load(a.path)
            if a.cmd=='validate':
                errors,warnings=validate(d);emit({'valid':not errors,'errors':errors,'warnings':warnings});return int(bool(errors))
            if a.cmd=='cost':emit(cost(d))
            if a.cmd=='status':
                r=status(d);emit(r);return int(not r['valid'])
        return 0
    except (OSError,ValueError,TypeError,KeyError,AttributeError,subprocess.CalledProcessError) as e:
        emit({'error':str(e)});return 1

if __name__=='__main__': sys.exit(main())
