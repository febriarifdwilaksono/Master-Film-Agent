#!/usr/bin/env python3
"""Package one ZIP per skill. Use --official-tools to invoke official validation/packaging."""
import argparse
import json
from pathlib import Path
import re
import shutil
import tempfile
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[1]
EXPECTED={'master-film-agent','cc-research-budget','cc-script-story','cc-art-continuity','cc-voice-director','cc-motion-prompt','cc-asset-manager','cc-render-operator','cc-quality-control','cc-post-production','cc-delivery-audit'}


def check(folder):
    entry=folder/'SKILL.md'
    text=entry.read_text(encoding='utf-8')
    m=re.match(r'^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n',text)
    if not m or m[1]!=folder.name or not json.loads(m[2]):raise ValueError(f'invalid frontmatter: {entry}')
    if len(json.loads(m[2]))>1024 or len(text.splitlines())>500:raise ValueError(f'entry too long: {entry}')
    if len(list(folder.rglob('SKILL.md')))!=1:raise ValueError(f'multiple entrypoints in {folder}')
    if not (folder/'agents/openai.yaml').is_file():raise ValueError(f'missing UI metadata: {folder}')
    for rel in re.findall(r'\]\((references/[^)]+)\)',text):
        if not (folder/rel).is_file():raise ValueError(f'missing reference: {folder/rel}')
    for f in (folder/'assets').glob('*.json'):json.loads(f.read_text(encoding='utf-8'))
    for f in folder.rglob('*'):
        if f.is_symlink():raise ValueError(f'unexpected symlink: {f}')


def package(folder,output,official):
    check(folder)
    output.mkdir(parents=True,exist_ok=True)
    # Stage a clean copy so prior local tests cannot leak Python cache files.
    with tempfile.TemporaryDirectory(prefix='master-film-package-') as temp:
        staged=Path(temp)/folder.name
        shutil.copytree(folder,staged,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.DS_Store'))
        if official:
            subprocess.run([sys.executable,str(official/'package_skill.py'),str(staged),str(output)],check=True)
        else:
            with zipfile.ZipFile(output/'skill.zip','w',zipfile.ZIP_DEFLATED) as z:
                for f in sorted(staged.rglob('*')):
                    if f.is_file():z.write(f,f.relative_to(staged.parent).as_posix())
    path=output/'skill.zip'
    with zipfile.ZipFile(path) as z:
        if z.testzip():raise ValueError(f'corrupted ZIP: {path}')
        if [x for x in z.namelist() if x.endswith('/SKILL.md')]!=[folder.name+'/SKILL.md']:raise ValueError(f'unexpected ZIP structure: {path}')
    return path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',default='dist')
    parser.add_argument('--official-tools',type=Path)
    args=parser.parse_args()
    output=Path(args.output).resolve()
    dirs={x.name:x for x in (ROOT/'skills').iterdir() if x.is_dir()}
    if set(dirs)!=EXPECTED:raise SystemExit(f'Unexpected skill directories: {sorted(set(dirs)^EXPECTED)}')
    result=[]
    for name,folder in sorted(dirs.items()):
        dest=output if name=='master-film-agent' else output/'specialists'/name
        result.append(package(folder,dest,args.official_tools))
    with zipfile.ZipFile(output/'Master-Film-Agent-Specialists.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in result:
            if f.parent!=output:z.write(f,f.relative_to(output).as_posix())
        z.write(ROOT/'README.md','README.md')
    print(json.dumps({'packaged':len(result),'official_validation_used':bool(args.official_tools),'paths':[str(f) for f in result]},indent=2))

if __name__=='__main__':main()
