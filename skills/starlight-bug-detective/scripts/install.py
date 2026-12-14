"""Install one self-contained Skill without overwriting local changes."""
from pathlib import Path
import os,argparse,shutil
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--skills-dir',type=Path);a=p.parse_args()
    base=a.skills_dir or Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))/'skills'
    target=base.resolve()/ROOT.name
    if target.exists() or target.is_symlink():p.error('Destination exists; compare changes before updating')
    if target==ROOT or target.is_relative_to(ROOT):p.error('Choose destination outside this Skill')
    shutil.copytree(ROOT,target,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.venv','outputs','out','.git'))
    print('Installed',target,'; refresh the Skill picker if needed')
if __name__=='__main__':main()
