"""Render the artist-approved source biography, milestones and radio references."""
from html import escape
import json,re

def build_about(root):
    data=json.loads((root/'content/about.json').read_text())
    paragraphs=''.join(f'<p>{escape(p)}</p>' for p in data['paragraphs'])
    milestones=[]
    for p in data['timeline']:
        title=escape(p['title'])
        if p.get('url'):title=f'<a href="{escape(p["url"])}">{title}</a>'
        role=f'<p class="milestone-role">{escape(p["role"])}</p>' if p.get('role') else ''
        milestones.append(f'<li><span class="milestone-year">{escape(p["year"])}</span><div><h3>{title}</h3>{role}<p>{escape(p["text"])}</p></div></li>')
    timeline=''.join(milestones)
    recordings=[]
    for r in data['radio']:
        recordings.append(f'''<article class="radio-card"><p class="radio-programme">{escape(r['programme'])}</p><h3>{escape(r['title'])}</h3><p class="radio-people">{escape(r['participants'])}</p><p>{escape(r['description'])}</p><time datetime="{r['date']}">{escape(r['date_label'])}</time><a class="text-link" href="{escape(r['url'])}" target="_blank" rel="noopener noreferrer">Listen on Apaçık Radyo<span class="sr-only"> (opens in a new tab)</span></a></article>''')
    section=f'''<section class="about-view" id="about" aria-labelledby="about-title" hidden><div class="about about-profile"><figure class="about-portrait"><img src="assets/about/kerim-arslan.webp" width="960" height="1200" alt="Kerim Arslan in front of a work from Alamet" loading="lazy" decoding="async"></figure><div class="about-story"><h2 id="about-title">Kerim Arslan</h2><div class="about-copy">{paragraphs}</div></div></div><section class="milestones" aria-labelledby="milestones-title"><h2 id="milestones-title">Selected milestones</h2><ol>{timeline}</ol></section><section class="radio-section" aria-labelledby="radio-title"><div class="radio-intro"><div><p class="kicker">Apaçık Radyo</p><h2 id="radio-title">In conversation</h2></div><p>Conversations on photography, independent art spaces and the ongoing life of Nelumbo Studios.</p></div><div class="radio-grid">{''.join(recordings)}</div><div class="radio-note"><p>Recordings hosted by Apaçık Radyo. Dates follow the station’s archive listings.</p><a class="text-link" href="https://destek.acikradyo.com.tr/" target="_blank" rel="noopener noreferrer">Support independent radio<span class="sr-only"> (opens in a new tab)</span></a></div></section></section>'''
    page=root/'index.html';s=page.read_text();s=re.sub(r'<!-- about:start -->.*?<!-- about:end -->',lambda _:'<!-- about:start -->\n'+section+'\n<!-- about:end -->',s,flags=re.S);page.write_text(s)
