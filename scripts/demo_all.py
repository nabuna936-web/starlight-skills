"""Run synthetic examples; browser helper stays in plan-only mode."""
import argparse,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    if a.output.exists():p.error('Output must be a new directory')
    a.output.mkdir(parents=True)
    for skill in sorted((ROOT/'skills').iterdir()):
        if (skill/'SKILL.md').is_file():subprocess.run([sys.executable,str(skill/'scripts/run.py'),str(skill/'examples/input.json'),'--output',str(a.output/skill.name)],check=True)
if __name__=='__main__':main()
