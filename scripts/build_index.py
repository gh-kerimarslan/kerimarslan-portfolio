"""Regenerate the static homepage project list from the curated JSON collection."""
from pathlib import Path
from html import escape
import json
import re
root = Path(__file__).resolve().parents[1]
projects = json.loads((root / 'content/projects.json').read_text())
order = ['alamet-the-omen', 'patek-philippe', 'girvak-fellow', 'anit-agaclar-tabiatin-sessiz-taniklari', 'f-a-l-l', 'red-bull', 'degerli-cag', 'dyson', 'macka-sanat-galerisi-gonul-nuhoglu', 'up-yukari', 'grundig', 'samsung-teamgalaxy-withgalaxy-isbirligi', 'rolex', 'mix-festival', 'nelumbo-studios', 'the-organics-event']
assert len(order) == len(set(order)) == len(projects)
by_slug = {p['slug']: p for p in projects}
parts=[]
for slug in order:
 p=by_slug[slug]
 video='<span class="film-label">Watch film</span>' if p['category']=='Film' else ''
 parts.append(f'''<article class="work-card" data-category="{escape(p['category'])}"><a href="project.html?slug={escape(p['slug'])}" aria-label="View {escape(p['title'])}"><div class="work-image"><img src="{escape(p['cover'])}" width="{p['width']}" height="{p['height']}" alt="{escape(p['title'])} — {escape(p['category'].lower())} project" loading="lazy" decoding="async">{video}</div><div class="work-caption"><div><h3>{escape(p['title'])}</h3><p>{escape(p['category'])}</p></div><span class="work-year">{escape(p['year'])}</span></div></a></article>''')
index=root/'index.html'
text=index.read_text()
text=re.sub(r'<!-- work:start -->.*?<!-- work:end -->',lambda _: '<!-- work:start -->\n'+'\n'.join(parts)+'\n<!-- work:end -->',text,flags=re.S)
index.write_text(text)
print(f'Built {len(parts)} project cards')
