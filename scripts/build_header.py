"""Build shared collection navigation with independent disclosure controls."""
from html import escape
import json,re
from pathlib import Path

def build_headers(root,projects):
    config=json.loads((root/'content/site-structure.json').read_text());labels=config['section_labels'];slugs=config['section_slugs']
    menus=[]
    chevron='<svg class="menu-chevron" viewBox="0 0 12 8" width="12" height="8" aria-hidden="true"><path d="M1 1.5 6 6.5 11 1.5" fill="none" stroke="currentColor" stroke-width="1"/></svg>'
    for section in ['Studio','Field','Art']:
        label=labels[section];slug=slugs[section];rows=[]
        for p in projects:
            if p['section']!=section or p.get('in_collection') is False:continue
            c=p.get('caption',{});name=c.get('title',p['title']);context=c.get('context','')
            subtitle=f'<span class="menu-project-context">{escape(context)}</span>' if context else ''
            rows.append(f'<li><a href="project.html?slug={escape(p["slug"])}"><span>{escape(name)}</span>{subtitle}</a></li>')
        menus.append(f'''<div class="collection-menu" data-collection="{section}"><a class="collection-link" href="./?section={slug}" data-section-link="{section}" data-section-label="{label}" data-section-slug="{slug}">{label.upper()}</a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu-{slug}" aria-label="Show {label} projects">{chevron}</button><div class="menu-panel" id="menu-{slug}" hidden><ul>{"".join(rows)}</ul></div></div>''')
    nav='<nav class="collection-nav" aria-label="Collections">NAV_BACK'+''.join(menus)+'<a class="about-nav" href="./?section=about" data-section-link="About" data-section-label="About" data-section-slug="about">ABOUT</a></nav>'
    for filename in ['index.html','project.html']:
        tag='h1' if filename=='index.html' else 'p'
        back='<button class="history-back" type="button" data-history-back hidden aria-label="Go back to the previous page">Back</button>' if filename=='index.html' else ''
        page_nav=nav.replace('NAV_BACK',back)
        header=f'''<header class="header"><div class="masthead-row"><a class="brand-home" href="./?section=field" data-home aria-label="Kerim Arslan, home"><img class="brand-mark" src="assets/brand/kerim-arslan-symbol.svg?v=r10" width="1048" height="912" alt=""><span class="wordmark">KERİM ARSLAN</span></a><{tag} class="masthead-slogan"><a href="./?section=field" data-home aria-label="Home, Field collection">Creating, curating, capturing.</a></{tag}><a class="header-mail" href="mailto:mail@kerimarslan.com.tr">Let’s talk</a></div>{page_nav}</header>'''
        page=root/filename;s=page.read_text();s=re.sub(r'<header class="header">.*?</header>',lambda _:header,s,flags=re.S);page.write_text(s)

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];build_headers(root,json.loads((root/'content/projects.json').read_text()))
