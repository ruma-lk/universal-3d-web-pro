"""Validate a visual review evidence contract; never judges pixel fidelity or verifies claims."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from datetime import date

CORE = ('identity','geometry_scale','layout','materials','environment','lighting_composition','provenance','technical','fallback')
METHODS = {'approved_model','licensed_scan','reference_modelled','survey_generated','authored_original','generic_support','placeholder'}
RESULTS = {'pass','fail','blocked','na'}
RIGHTS = {'owned','licensed','permission','public-domain','reference-only','unknown'}
def nonempty(value):
    return isinstance(value,str) and bool(value.strip())
def records(report,key,errors):
    entries=report.get(key,[])
    if not isinstance(entries,list):
        errors.append(f'{key} must be a list'); return {}
    index={}
    for entry in entries:
        if not isinstance(entry,dict) or not nonempty(entry.get('id')) or entry['id'] in index:
            errors.append(f'{key}: records need unique nonempty IDs'); continue
        index[entry['id']]=entry
    return index
def verify_file(root,item,errors,where,image=False):
    filename=item.get('path')
    digest=item.get('sha256')
    if not nonempty(filename) or not isinstance(digest,str) or not re.fullmatch(r'[a-fA-F0-9]{64}',digest):
        errors.append(f'{where}: path and sha256 required'); return
    try:
        candidate=Path(filename)
        if candidate.is_absolute(): raise ValueError('absolute path')
        p=(root/candidate).resolve()
        p.relative_to(root)
        if not p.is_file(): raise ValueError('missing file')
        with p.open('rb') as handle:
            head=handle.read(16)
            if image and not (head.startswith(b'\x89PNG\r\n\x1a\n') or head.startswith(b'\xff\xd8\xff') or (head[:4]==b'RIFF' and head[8:12]==b'WEBP')):
                raise ValueError('unrecognized image signature')
            h=hashlib.sha256(head)
            for block in iter(lambda:handle.read(1024*1024),b''):h.update(block)
        if h.hexdigest()!=digest.lower(): raise ValueError('hash mismatch')
    except (OSError,ValueError,RuntimeError) as exc:
        errors.append(f'{where}: invalid evidence file ({exc})')
def evaluate(report,root):
    errors=[]; blockers=[]
    if not isinstance(report,dict):return ['report must be an object'],[]
    if report.get('schema_version')!=1:errors.append('Unsupported schema_version')
    level=report.get('target_level')
    if type(level) is not int or level not in (1,2,3,4):errors.append('target_level must be 1–4')
    if report.get('subject_kind') not in ('real','fictional','abstract'):errors.append('Invalid subject_kind')
    context=report.get('context')
    if context not in ('landmark','architecture','product','environment','other'):errors.append('Invalid context')
    if report.get('subject_kind')=='real' and level in (1,2) and not nonempty(report.get('style_agreement')):blockers.append('real subject prototype/stylized target requires explicit agreement evidence')
    for key in ('subject','phase'):
        if not nonempty(report.get(key)):errors.append(f'{key} required')
    status=report.get('status')
    if status not in ('blocked','ready'):errors.append('status must be blocked or ready')
    stated=report.get('blockers',[])
    if not isinstance(stated,list) or any(not nonempty(x) for x in stated):errors.append('blockers must be a list of descriptions')
    else:blockers.extend(stated)
    if status=='blocked':blockers.append('report status is blocked')
    references=records(report,'references',errors)
    assets=records(report,'assets',errors)
    captures=records(report,'captures',errors)
    root=Path(root).resolve()
    for key,ref in references.items():
        if not nonempty(ref.get('source')) or not nonempty(ref.get('view')) or ref.get('rights') not in RIGHTS:errors.append(f'reference {key}: source, view and rights required')
    def ids(item,field,index,where,required=False):
        seq=item.get(field,[])
        if not isinstance(seq,list) or any(not isinstance(i,str) or i not in index for i in seq):
            errors.append(f'{where}: invalid {field}');return False
        if required and not seq:blockers.append(f'{where}: missing {field}');return False
        return bool(seq)
    for key,a in assets.items():
        where=f'asset {key}'
        if a.get('method') not in METHODS or a.get('rights') not in RIGHTS or not nonempty(a.get('role')) or not nonempty(a.get('source')) or type(a.get('identity_critical')) is not bool:errors.append(f'{where}: missing/invalid metadata')
        if a.get('status') not in ('final','placeholder','missing'):errors.append(f'{where}: invalid status')
        if a.get('status')=='final':
            verify_file(root,a,errors,where)
            if a.get('rights') not in {'owned','licensed','permission','public-domain'}:blockers.append(f'{where}: rights not cleared')
            if a.get('method')=='placeholder':blockers.append(f'{where}: placeholder method marked final')
        else:blockers.append(f'{where}: not final')
        ids(a,'reference_ids',references,where,required=bool(a.get('identity_critical')) and level in (3,4))
        if a.get('identity_critical') and level in (3,4):
            linked={i for i in a.get('reference_ids',[]) if isinstance(i,str) and i in references} if isinstance(a.get('reference_ids'),list) else set()
            if len(linked)<3 or len({references[i].get('source') for i in linked if nonempty(references[i].get('source'))})<3:
                blockers.append(f'{where}: three independent canonical source locators required')
            accepted={'approved_model','licensed_scan','reference_modelled','survey_generated'}
            if report.get('subject_kind')!='real':accepted.add('authored_original')
            if a.get('method') not in accepted or a.get('status')!='final':blockers.append(f'{where}: identity-critical approximation not accepted')
    for key,c in captures.items():
        where=f'capture {key}'
        if c.get('device') not in ('desktop','mobile') or not all(nonempty(c.get(v)) for v in ('view','camera','environment','quality','time_seed')):errors.append(f'{where}: view/device/camera/environment/quality/time_seed required')
        viewport=c.get('viewport')
        if not isinstance(viewport,dict) or any(type(viewport.get(k)) is not int or viewport[k]<=0 for k in ('width','height')):
            errors.append(f'{where}: positive integer viewport width and height required')
        if c.get('origin')!='actual-render':blockers.append(f'{where}: not an actual render')
        verify_file(root,c,errors,where,image=True)
        ids(c,'reference_ids',references,where,required=level in (3,4))
    if level in (3,4):
        if len(references)<3:blockers.append('at least three distinct canonical source views required')
        if len({r.get('source') for r in references.values() if nonempty(r.get('source'))})<3:blockers.append('distinct canonical source locators required')
        if len({r.get('view') for r in references.values() if nonempty(r.get('view'))})<3:blockers.append('distinct source-view coverage missing')
        if not any(a.get('identity_critical') is True for a in assets.values()):blockers.append('identity-critical asset inventory missing')
        if len({c.get('view') for c in captures.values() if nonempty(c.get('view'))})<3:blockers.append('at least three distinct captured views required')
        if len({c.get('sha256','').lower() for c in captures.values() if nonempty(c.get('sha256'))})<3:blockers.append('at least three distinct capture files required')
        if len({i for c in captures.values() for i in (c.get('reference_ids') if isinstance(c.get('reference_ids'),list) else []) if isinstance(i,str) and i in references})<3:blockers.append('captured views need at least three reference IDs')
    if not {'desktop','mobile'}.issubset({c.get('device') for c in captures.values() if nonempty(c.get('device'))}):blockers.append('desktop and mobile capture evidence required')
    criteria=report.get('criteria',{})
    if not isinstance(criteria,dict):errors.append('criteria must be an object');criteria={}
    for key in CORE+(('close_detail',) if level==4 else ()):
        c=criteria.get(key)
        if not isinstance(c,dict):blockers.append(f'criterion {key}: missing');continue
        result=c.get('result');where=f'criterion {key}'
        if result not in RESULTS or not nonempty(c.get('observations')):errors.append(f'{where}: result and observations required')
        if result=='na':
            if key not in ('layout','environment') or context in ('landmark','architecture','environment'):blockers.append(f'{where}: cannot waive')
            if not nonempty(c.get('rationale')):errors.append(f'{where}: na rationale required')
        elif result!='pass':blockers.append(f'{where}: {result}')
        elif result=='pass':
            ids(c,'capture_ids',captures,where,True)
            if key=='fallback':
                linked=c.get('capture_ids',[])
                devices={captures[i].get('device') for i in linked if isinstance(i,str) and i in captures and nonempty(captures[i].get('device'))} if isinstance(linked,list) else set()
                if not {'desktop','mobile'}.issubset(devices):blockers.append(f'{where}: desktop and mobile evidence required')
            ids(c,'reference_ids',references,where,level in (3,4) and key not in ('technical','fallback'))
    review=report.get('review',{})
    if not isinstance(review,dict):errors.append('review must be an object');review={}
    if not nonempty(review.get('reviewer')) or review.get('kind') not in ('agent','human','qualified-expert'):blockers.append('reviewer and review kind required')
    try:date.fromisoformat(review.get('date',''))
    except (ValueError,TypeError):blockers.append('review date required')
    tech=report.get('technical',{})
    if not isinstance(tech,dict) or tech.get('result')!='pass' or not nonempty(tech.get('observations')):blockers.append('technical checks not recorded as passing')
    return errors,blockers

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('report',type=Path)
    parser.add_argument('--root',type=Path,default=Path.cwd(),help='Project root for local evidence paths')
    args=parser.parse_args()
    try:
        report=json.loads(args.report.read_text(encoding='utf-8'))
        errors,blockers=evaluate(report,args.root)
    except (OSError,ValueError,TypeError) as exc:
        print(json.dumps({'status':'invalid','errors':[str(exc)]}));return 1
    print(json.dumps({'status':'invalid' if errors else 'blocked' if blockers else 'evidence-contract-pass','errors':errors,'blockers':blockers,'note':'Structural evidence checks only; visual accuracy and attestations require actual review.'},indent=2))
    return 1 if errors else 2 if blockers else 0
if __name__=='__main__':raise SystemExit(main())
