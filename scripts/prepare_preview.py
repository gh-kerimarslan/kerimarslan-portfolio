"""Prepare only public portfolio source and empty office UI for static hosting."""
from pathlib import Path
import shutil
root=Path(__file__).resolve().parents[1];out=root/'dist';out.mkdir(exist_ok=True)
for p in root.glob('*.html'):shutil.copy2(p,out/p.name)
for name in ['assets','content']:shutil.copytree(root/name,out/name,dirs_exist_ok=True)
shutil.copy2(root/'robots.txt',out/'robots.txt')
print('Static preview ready:',out)
