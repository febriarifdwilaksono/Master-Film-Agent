import copy
import importlib.util
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('project_guard',ROOT/'skills/master-film-agent/scripts/project_guard.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)

class GuardTests(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((ROOT/'skills/master-film-agent/assets/production.template.json').read_text(encoding='utf-8'))
        self.d['project']['total_frames']=480
        self.d['budget'].update(limit=1.0,approved=True,price_verified_at='example')
        self.d['assets']=[{'id':'A1','verified':True,'path':'reference.png','approved_destinations':['replicate.com']},{'id':'A2','verified':True,'path':'take.mp4','approved_destinations':[]}]
        self.d['shots']=[{'id':'S1','start_frame':0,'end_frame_exclusive':240,'reference_asset_ids':['A1'],'selected_attempt_id':'T1'},{'id':'S2','start_frame':240,'end_frame_exclusive':480,'reference_asset_ids':['A1'],'predecessor_id':'S1','selected_attempt_id':None}]
        self.d['attempts']=[{'id':'T1','shot_id':'S1','number':1,'provider':'replicate.com','status':'succeeded','job_id':'synthetic-job','input_fingerprint':'example-hash','qa_verdict':'PASS','qa_evidence':['synthetic evidence'],'output_asset_id':'A2','estimated_cost':.05,'actual_cost':None}]
    def test_valid_and_ready(self):
        self.assertFalse(guard.validate(self.d)[0]);self.assertEqual(guard.status(self.d)['accepted'],['S1']);self.assertEqual(guard.status(self.d)['input_ready_candidates'],['S2'])
    def test_gap(self):
        self.d['shots'][1]['start_frame']=241;self.assertTrue(guard.validate(self.d)[0])
    def test_unaccepted_selection(self):
        self.d['attempts'][0]['qa_verdict']='RETAKE';self.assertTrue(guard.validate(self.d)[0])
    def test_unknown_submission(self):
        self.d['attempts'].append({'id':'T2','shot_id':'S2','number':1,'status':'submission_unknown','qa_verdict':'pending','input_fingerprint':'u','estimated_cost':.05})
        state=guard.status(self.d);self.assertEqual(state['unresolved_attempts'],['T2']);self.assertEqual(state['input_ready_candidates'],[])
    def test_failed_estimate_is_counted(self):
        self.d['attempts'].append({'id':'T2','shot_id':'S2','number':1,'status':'failed','qa_verdict':'pending','input_fingerprint':'x','estimated_cost':.05})
        self.assertEqual(guard.cost(self.d)['conservative_exposure'],'0.10')
    def test_actual_supersedes_estimate(self):
        self.d['attempts'][0]['actual_cost']=.03;self.assertEqual(guard.cost(self.d)['conservative_exposure'],'0.03')
    def test_unknown_cost_blocks_budget(self):
        self.d['attempts'][0]['estimated_cost']=None;self.assertFalse(guard.cost(self.d)['budget_allows_more'])
    def test_overbudget(self):
        self.d['budget']['limit']=.01;self.assertTrue(guard.validate(self.d)[0])
    def test_false_delivery(self):
        self.d['delivery']['status']='delivered';self.assertTrue(guard.validate(self.d)[0])
    def test_duplicate_job(self):
        a=copy.deepcopy(self.d['attempts'][0]);a.update(id='T2',number=2);self.d['attempts'].append(a);self.assertTrue(guard.validate(self.d)[0])

if __name__=='__main__': unittest.main()
