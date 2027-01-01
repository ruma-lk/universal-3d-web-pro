import importlib.util, tempfile, unittest, json, struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
installer=module('installer',ROOT/'scripts/install.py')
glb=module('glb',ROOT/'skills/universal-3d-web-pro/scripts/inspect_glb.py')
class PackTests(unittest.TestCase):
    def test_install_all_project_targets(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            for agent in ['claude','opencode','codex']:
                dest=installer.destination(agent,'project',root)
                installer.install(dest)
                self.assertTrue((dest/'SKILL.md').is_file())
                self.assertEqual((dest/'SKILL.md').read_bytes(),(installer.SOURCE/'SKILL.md').read_bytes())
                self.assertEqual(len(list((dest/'references').glob('*.md'))),37)
                with self.assertRaises(FileExistsError):installer.install(dest)
    def test_glb_valid_and_truncated(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'a.glb'
            payload=json.dumps({'asset':{'version':'2.0'},'meshes':[]}).encode()
            payload+=b' '*(-len(payload)%4)
            data=struct.pack('<4sII',b'glTF',2,20+len(payload))+struct.pack('<I4s',len(payload),b'JSON')+payload
            path.write_bytes(data)
            self.assertEqual(glb.inspect(path)['meshes'],0)
            path.write_bytes(data[:-1])
            with self.assertRaises(ValueError):glb.inspect(path)
if __name__=='__main__':unittest.main()
