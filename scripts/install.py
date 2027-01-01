"""Install the complete skill directory without overwriting an existing skill."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

NAME='universal-3d-web-pro'
SOURCE=Path(__file__).resolve().parents[1]/'skills'/NAME

def destination(agent,scope,project,home=None):
    home=Path.home() if home is None else home
    if scope=='project':
        return project/{'claude':'.claude/skills','opencode':'.opencode/skills','codex':'.agents/skills'}[agent]/NAME
    config=Path(os.environ.get('XDG_CONFIG_HOME') or home/'.config')
    return {'claude':home/'.claude/skills','opencode':config/'opencode/skills','codex':home/'.agents/skills'}[agent]/NAME

def install(dest,source=SOURCE):
    if dest.exists() or dest.is_symlink(): raise FileExistsError(f"Existing skill preserved: {dest}")
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.skill-stage-',dir=dest.parent) as temp:
        stage=Path(temp)/NAME
        shutil.copytree(source,stage,ignore=shutil.ignore_patterns("node_modules","dist","__pycache__","*.pyc",".git"))
        # Reserve the destination atomically. Copy into directory we own; never overwrite.
        dest.mkdir()
        try: shutil.copytree(stage,dest,dirs_exist_ok=True)
        except Exception:
            shutil.rmtree(dest);raise
    return dest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--agent',choices=['claude','opencode','codex'],required=True)
    p.add_argument('--scope',choices=['project','user'],default='project')
    p.add_argument('--project',type=Path,default=Path.cwd())
    p.add_argument('--dry-run',action='store_true')
    a=p.parse_args()
    dest=destination(a.agent,a.scope,a.project.resolve())
    if a.dry_run: print(dest);return
    try: print(install(dest))
    except OSError as e: p.exit(1,str(e)+'\n')
if __name__=='__main__':main()
