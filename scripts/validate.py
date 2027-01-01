"""Validate repository shape, linked resources, frontmatter, preset routing and technique count."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/'skills'/'universal-3d-web-pro'

def validate():
    master=(SKILL/'SKILL.md').read_text(encoding='utf-8')
    errors=[]
    if not re.match(r'^---\nname: universal-3d-web-pro\ndescription: [^\n]+\n---\n',master):errors.append('Invalid master frontmatter')
    if len(master.splitlines())>500:errors.append('Master exceeds context budget')
    references=list((SKILL/'references').glob('*.md'))
    if len(references)!=37 or sorted(int(f.name[:2]) for f in references)!=list(range(1,38)):errors.append('Expected exactly modules 01–37')
    techniques=sum(len(re.findall(r'^### ',i.read_text(encoding='utf-8'),re.M)) for i in references)
    if techniques<220:errors.append('Expected at least 220 techniques')
    links=re.findall(r'\]\(([^)]+)\)',master)
    for link in links:
        if not (SKILL/link).is_file():errors.append(f'Missing link: {link}')
    for file in references:
        if 'references/'+file.name not in links:errors.append(f'Unrouted module: {file.name}')
        content=file.read_text(encoding='utf-8')
        if content.count('### ')!=content.count('- Implementation:') or content.count('### ')!=content.count('- Acceptance:'):errors.append(f'Missing acceptance criteria: {file.name}')
    presets=json.loads((SKILL/'assets/presets/presets.json').read_text(encoding='utf-8'))
    if len(presets)<17 or len({p['id'] for p in presets})!=len(presets):errors.append('Invalid preset inventory')
    for p in presets:
        for module in p['modules']:
            if not (SKILL/'references'/module).is_file():errors.append(f'Unknown preset module: {module}')
        if not all(any(m.startswith(n) for m in p['modules']) for n in ['01-','20-','23-','24-']):errors.append(f'Mandatory projection missing: {p["id"]}')
    if not any(p['id']=='heritage-landmark' and all(any(m.startswith(f'{n:02}-') for m in p['modules']) for n in range(26,38)) for p in presets):errors.append('Heritage fidelity routes missing')
    for project in ['threejs','r3f','babylon','native']:
        package=json.loads((SKILL/'assets/templates'/project/'package.json').read_text(encoding='utf-8'))
        if 'build' not in package['scripts']:errors.append(f'Missing build: {project}')
    if errors:raise SystemExit('\n'.join(errors))
    print(f'Validated {len(references)} modules, {techniques} techniques, {len(presets)} routed presets and {len(links)} resource links.')
if __name__=='__main__':validate()
