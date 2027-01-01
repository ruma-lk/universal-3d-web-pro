import copy, hashlib, importlib.util, json, struct, subprocess, sys, tempfile, unittest, zlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills/universal-3d-web-pro'
SCRIPT=SKILL/'scripts/visual_gate.py'
spec=importlib.util.spec_from_file_location('visual_gate',SCRIPT)
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)

def png(color):
    def chunk(kind,data):
        return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b'\0'+bytes(color)))+chunk(b'IEND',b'')

def write(root,name,data):
    (root/name).write_bytes(data)
    return {'path':name,'sha256':hashlib.sha256(data).hexdigest()}

def positive(root):
    refs=[{'id':f'r{i}','source':f'local mock reference {i}','view':v,'rights':'reference-only'} for i,v in enumerate(('front','profile','rear'))]
    captures=[{'id':f'c{i}','view':v,'device':'mobile' if i==2 else 'desktop','viewport':{'width':390,'height':844} if i==2 else {'width':1280,'height':720},'camera':f'mock angle {i}','environment':'synthetic unit test, no browser','quality':'test','time_seed':'0','origin':'actual-render','reference_ids':[f'r{i}'],**write(root,f'{i}.png',png((i,20,40)))} for i,v in enumerate(('front','profile','rear'))]
    a={'id':'asset','role':'hero','source':'synthetic test only','method':'reference_modelled','identity_critical':True,'rights':'owned','status':'final','reference_ids':['r0','r1','r2'],**write(root,'test.asset',b'synthetic fixture')}
    return {'schema_version':1,'subject':'synthetic evidence contract test; not an actual render','subject_kind':'real','context':'landmark','target_level':3,'phase':'test','status':'ready','blockers':[], 'references':refs,'captures':captures,'assets':[a],'criteria':{k:{'result':'pass','observations':'Synthetic test value','reference_ids':['r0'],'capture_ids':['c0','c2'] if k=='fallback' else ['c0']} for k in gate.CORE},'review':{'reviewer':'synthetic fixture','date':'2027-01-01','kind':'agent'},'technical':{'result':'pass','observations':'Synthetic test; not a runtime result'}}

class VisualGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.report=positive(self.root)
    def tearDown(self):self.tmp.cleanup()
    def test_structure_pass_synthetic_only(self):
        self.assertEqual(gate.evaluate(self.report,self.root),([],[]))
    def test_sigiriya_negative_regression(self):
        path=SKILL/'assets/fidelity/sigiriya-regression.json'
        report=json.loads(path.read_text(encoding='utf-8'))
        errors,blocked=gate.evaluate(report,self.root)
        self.assertEqual(errors,[]);self.assertTrue(any('identity' in b for b in blocked))
        report['status']='ready';report['blockers']=[]
        self.assertTrue(gate.evaluate(report,self.root)[1])
        proc=subprocess.run([sys.executable,str(SCRIPT),str(path),'--root',str(self.root)],capture_output=True,text=True)
        self.assertEqual(proc.returncode,2)
    def test_generic_or_placeholder_hero_rejected(self):
        for method in ('generic_support','placeholder','authored_original'):
            report=copy.deepcopy(self.report);report['assets'][0]['method']=method
            self.assertTrue(any('identity-critical approximation' in x for x in gate.evaluate(report,self.root)[1]))
    def test_unknown_license_and_missing_asset_rejected(self):
        self.report['assets'][0]['rights']='unknown'
        self.assertTrue(any('rights not cleared' in x for x in gate.evaluate(self.report,self.root)[1]))
        self.report['assets']=[]
        self.assertTrue(any('asset inventory' in x for x in gate.evaluate(self.report,self.root)[1]))
    def test_duplicate_views_or_captures_rejected(self):
        self.report['captures'][1]['view']='front';self.report['captures'][2]['view']='front'
        self.assertTrue(any('distinct captured views' in x for x in gate.evaluate(self.report,self.root)[1]))
        self.report['captures'][1].update({'path':self.report['captures'][0]['path'],'sha256':self.report['captures'][0]['sha256']})
        self.assertTrue(any('distinct capture files' in x for x in gate.evaluate(self.report,self.root)[1]))
    def test_tampered_or_escaped_file_invalid(self):
        self.report['captures'][0]['sha256']='0'*64
        self.assertTrue(any('hash mismatch' in x for x in gate.evaluate(self.report,self.root)[0]))
        self.report['captures'][0]['path']='../escape.png'
        self.assertTrue(gate.evaluate(self.report,self.root)[0])
    def test_unreviewed_and_waived_identity_rejected(self):
        self.report['criteria']['identity']={'result':'na','rationale':'not available','observations':'skipped'}
        self.report['review']={}
        self.assertTrue(any('cannot waive' in x for x in gate.evaluate(self.report,self.root)[1]))
        self.assertTrue(any('reviewer' in x for x in gate.evaluate(self.report,self.root)[1]))
    def test_level_four_additional_details(self):
        self.report['target_level']=4
        self.assertTrue(any('close_detail' in x for x in gate.evaluate(self.report,self.root)[1]))
    def test_missing_reference_and_mobile(self):
        self.report['captures'][2]['device']='desktop';self.report['captures'][0]['reference_ids']=['not-found']
        errors,blocked=gate.evaluate(self.report,self.root)
        self.assertTrue(any('reference_ids' in x for x in errors))
        self.assertTrue(any('desktop and mobile' in x for x in blocked))
    def test_independent_source_and_critical_asset_coverage(self):
        self.report['references'][1]['source']=self.report['references'][0]['source']
        self.report['assets'][0]['reference_ids']=['r0']
        blocked=gate.evaluate(self.report,self.root)[1]
        self.assertTrue(any('distinct canonical source locators' in x for x in blocked))
        self.assertTrue(any('three independent canonical source' in x for x in blocked))
    def test_viewport_and_fallback_evidence(self):
        self.report['captures'][0]['viewport']={'width':0,'height':800}
        self.report['criteria']['fallback']['capture_ids']=['c0']
        errors,blocked=gate.evaluate(self.report,self.root)
        self.assertTrue(any('viewport' in x for x in errors))
        self.assertTrue(any('desktop and mobile evidence required' in x for x in blocked))
    def test_landmark_context_and_low_style_agreement(self):
        self.report['criteria']['layout']={'result':'na','observations':'skipped','rationale':'not relevant'}
        self.report['target_level']=2
        blocked=gate.evaluate(self.report,self.root)[1]
        self.assertTrue(any('cannot waive' in x for x in blocked))
        self.assertTrue(any('explicit agreement' in x for x in blocked))
    def test_nonrender_blocked_and_nonimage_invalid(self):
        self.report['captures'][0]['origin']='generated-reference'
        self.assertTrue(any('not an actual render' in x for x in gate.evaluate(self.report,self.root)[1]))
        self.report['captures'][0].update(write(self.root,'fake.png',b'not an image'))
        self.assertTrue(any('image signature' in x for x in gate.evaluate(self.report,self.root)[0]))
if __name__=='__main__': unittest.main()
