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
    nav='<nav class="collection-nav" aria-label="Collections">'+''.join(menus)+'<a class="about-nav" href="./?section=about" data-section-link="About" data-section-label="About" data-section-slug="about">ABOUT</a></nav>'
    social_icons={
        'Behance': '<svg viewBox="0 0 24 24" aria-hidden="true"><text x=".5" y="18" font-family="Helvetica,Arial,sans-serif" font-size="18" font-weight="700" letter-spacing="-1.5">Bē</text></svg>',
        'Instagram': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4.7" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.8" r="1.1"/></svg>',
        'Vimeo': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 6.5c-.1 2.1-1.6 5.1-4.5 8.9-3 3.9-5.5 5.8-7.6 5.8-1.3 0-2.4-1.2-3.3-3.6L3.7 8.7C2.8 6.3 2 5.2 1.2 5.6L0 6.4 0 4.8 4.5 1c1.5-1.1 2.6-.6 3.3 1.6.6 2.1 1.3 6.3 1.8 8.2.6 2.6 1.3 3.8 2 3.8.5 0 1.2-.8 2.2-2.5 1-1.7 1.5-3 1.6-3.9.1-1.5-.5-2.2-1.8-2.2-.6 0-1.2.1-1.9.4 1.3-4.3 3.7-6.2 7.2-5.6 2.5.4 3.6 2.3 3.1 5.7Z" transform="translate(1 1) scale(.88)"/></svg>'
    }
    social_urls={'Behance':'https://www.behance.net/kerimarslan','Instagram':'https://www.instagram.com/imkerimarslan/','Vimeo':'https://vimeo.com/kerimarslan'}
    socials=''.join(f'<a class="header-social" href="{social_urls[name]}" aria-label="{name} (opens in a new tab)" target="_blank" rel="noopener noreferrer">{icon}</a>' for name,icon in social_icons.items())
    identity='<div class="header-connections"><a class="brand-home" href="./?section=field" data-home aria-label="Kerim Arslan, home"><img class="brand-mark" src="assets/brand/kerim-arslan-symbol.svg?v=r15" width="1048" height="912" alt=""></a><div class="header-socials" aria-label="Social profiles">'+socials+'</div></div>'
    for filename in ['index.html','project.html']:
        tag='h1' if filename=='index.html' else 'p'
        page_nav=nav
        header=f'''<header class="header"><div class="masthead-row">{page_nav}<{tag} class="masthead-slogan"><a href="./?section=field" data-home aria-label="Home, Field collection">CREATING, CURATING, CAPTURING.</a></{tag}>{identity}</div></header>'''
        page=root/filename;s=page.read_text();s=re.sub(r'<header class="header">.*?</header>',lambda _:header,s,flags=re.S);page.write_text(s)

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1];build_headers(root,json.loads((root/'content/projects.json').read_text()))
