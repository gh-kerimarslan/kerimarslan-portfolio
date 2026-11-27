"""Build the project list using the artist's original Studio / Field / Art structure."""
from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parents[1]
projects=json.loads((root/'content/projects.json').read_text())
assert len({p['slug'] for p in projects})==len(projects)
parts=[]
for p in projects:
 video='<span class="film-label">Watch film</span>' if p['category']=='Film' else ''
 hidden=' hidden' if p['section']!='Field' else ''
 parts.append(f'''<article class="work-card" data-section="{escape(p['section'])}"{hidden}><a href="project.html?slug={escape(p['slug'])}" aria-label="View {escape(p['title'])}"><div class="work-image"><img src="{escape(p['cover'])}" width="{p['width']}" height="{p['height']}" alt="{escape(p['title'])}" loading="lazy" decoding="async">{video}</div><div class="work-caption"><div><h3>{escape(p['title'])}</h3></div><span class="work-year">{escape(p['year'])}</span></div></a></article>''')
p=root/'index.html';s=p.read_text();s=re.sub(r'<!-- work:start -->.*?<!-- work:end -->',lambda _:'<!-- work:start -->\n'+'\n'.join(parts)+'\n<!-- work:end -->',s,flags=re.S);p.write_text(s)
print('Built',len(parts),'projects in the original structure')
