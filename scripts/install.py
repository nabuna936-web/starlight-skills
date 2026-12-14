"""Install selected Skills without overwriting local changes."""
import argparse,os,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--list',action='store_true');g.add_argument('--all',action='store_true');g.add_argument('--skill')
    p.add_argument('--skills-dir',type=Path);a=p.parse_args()
    available={s.name:s for s in (ROOT/'skills').iterdir() if s.is_dir() and (s/'SKILL.md').is_file()}
    if a.list:print('\n'.join(sorted(available)));return
    if a.skill and a.skill not in available:p.error('Unknown Skill; use --list')
    names=sorted(available) if a.all else [a.skill]
    base=(a.skills_dir or Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))/'skills').resolve()
    for name in names:
        target=base/name
        if target.exists() or target.is_symlink():p.error('Destination exists: '+str(target))
        if target==available[name] or target.is_relative_to(available[name]):p.error('Choose destination outside source')
    for name in names:
        shutil.copytree(available[name],base/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc','.venv','outputs','out','.git'))
        print('Installed',base/name)
    print('Refresh your Skill picker. Dependencies are not installed automatically.')
if __name__=='__main__':main()
