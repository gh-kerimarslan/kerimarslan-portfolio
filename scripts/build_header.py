"""Build shared, accessible collection disclosures for both page types."""
from html import escape
import json,re
from pathlib import Path

def build_headers(root,projects):
    menus=[]
    chevron='<svg class="menu-chevron" viewBox="0 0 12 8" width="12" height="8" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="1"/></svg>'
    for section in ['Studio','Field','Art']:
        rows=[]
        for p in projects:
            if p['section']!=section or p.get('in_collection') is False:continue
            c=p.get('caption',{});label=c.get('title',p['title']);context=c.get('context','')
            subtitle=f'<span class="menu-project-context">{escape(context)}</span>' if context else ''
            rows.append(f'<li><a href="project.html?slug={escape(p["slug"])}"><span>{escape(label)}</span>{subtitle}</a></li>')
        menus.append(f'''<details class="collection-menu" data-collection="{section}"><summary aria-label="Browse {section.upper()} projects">{section.upper()}{chevron}</summary><div class="menu-panel"><a class="menu-view-all" href="./?section={section.lower()}#work" data-section-link="{section}">View all {section.upper()}</a><ul>{"".join(rows)}</ul></div></details>''')
    nav='<nav class="collection-nav" aria-label="Collections">'+''.join(menus)+'<a class="about-nav" href="./#about">ABOUT</a></nav>'
    for filename in ['index.html','project.html']:
        heading_tag='h1' if filename=='index.html' else 'p'
        header=f'''<header class="header"><div class="masthead-row"><a class="brand-home" href="./" aria-label="Kerim Arslan, home"><img class="brand-mark" src="assets/brand/kerim-arslan-mark.png" width="719" height="629" alt=""><span class="wordmark">KERİM ARSLAN</span></a><{heading_tag} class="masthead-slogan">Creating, Curating, Capturing.</{heading_tag}><a class="header-mail" href="mailto:mail@kerimarslan.com.tr">Let’s talk</a></div>{nav}</header>'''
        page=root/filename;s=page.read_text();s=re.sub(r'<header class="header">.*?</header>',lambda _:header,s,flags=re.S);page.write_text(s)

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    build_headers(root,json.loads((root/'content/projects.json').read_text()))
