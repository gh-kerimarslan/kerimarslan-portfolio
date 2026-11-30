"""Build the project list using the artist's original Studio / Field / Art structure."""
from pathlib import Path
from html import escape
import json,re
root=Path(__file__).resolve().parents[1]
projects=json.loads((root/'content/projects.json').read_text())
assert len({p['slug'] for p in projects})==len(projects)
parts=[]
for p in projects:
 if p.get("in_collection") is False: continue
 video='<span class="film-label">Watch film</span>' if p['category']=='Film' else ''
 hidden=' hidden' if p['section']!='Field' else ''
 caption=p.get('caption',{})
 title=escape(caption.get('title',p['title']))
 context=caption.get('context','')
 work=caption.get('work',p['category'])
 context_line=f'<p class="work-context">{escape(context)}</p>' if context else ''
 scope=caption.get('scope','')
 scope_line=f'<span class="work-scope">{escape(scope)}</span>' if scope else ''
 work_line=f'<p class="work-type">{escape(work)}{scope_line}</p>' if work else ''
 agency=caption.get('agency',p.get('agency',''))
 credits=([f'Agency: {agency}'] if agency else [])+([p['year']] if p['year'] else [])
 year_line=f'<p class="work-date">{escape(" · ".join(credits))}</p>' if credits else ''
 crop=f' style="--cover-scale:{float(p["cover_scale"]):g}"' if 'cover_scale' in p else ''
 caption_html=f'<div class="work-caption"><h3>{title}</h3>{context_line}{work_line}{year_line}</div>'
 project_href=f'project.html?slug={escape(p["slug"])}'
 project_label=f'View {escape(p["title"])}'
 motion=p.get('cover_motion')
 if motion:
  poster=f'<picture><source media="(max-width: 650px)" srcset="{escape(motion["mobile_poster"])}"><img src="{escape(motion["desktop_poster"])}" width="{motion["desktop_width"]}" height="{motion["desktop_height"]}" alt="{escape(p["title"])}" loading="lazy" decoding="async"></picture>'
  film=f'<video class="cover-motion" data-cover-motion data-title="{escape(p["title"])}" data-desktop-src="{escape(motion["desktop"])}" data-mobile-src="{escape(motion["mobile"])}" preload="none" muted loop playsinline aria-hidden="true" tabindex="-1"></video>'
  controls=f'<button class="cover-motion-toggle" type="button" aria-label="Pause motion for {escape(p["title"])}" hidden>Pause</button>'
  parts.append(f'<article class="work-card motion-card" data-section="{escape(p["section"])}"{hidden}><div class="work-image motion-cover"><a class="work-cover-link" href="{project_href}" aria-label="{project_label}">{poster}{film}</a>{controls}</div><a href="{project_href}">{caption_html}</a></article>')
 else:
  parts.append(f'''<article class="work-card" data-section="{escape(p['section'])}"{hidden}><a href="{project_href}" aria-label="{project_label}"><div class="work-image"><img src="{escape(p['cover'])}" width="{p['width']}" height="{p['height']}" alt="{escape(p['title'])}" loading="lazy" decoding="async"{crop}>{video}</div>{caption_html}</a></article>''')

p=root/'index.html';s=p.read_text();s=re.sub(r'<!-- work:start -->.*?<!-- work:end -->',lambda _:'<!-- work:start -->\n'+'\n'.join(parts)+'\n<!-- work:end -->',s,flags=re.S);p.write_text(s)
print('Built',len(parts),'collection projects in the original structure')

from build_header import build_headers
build_headers(root,projects)

from build_about import build_about
build_about(root)
