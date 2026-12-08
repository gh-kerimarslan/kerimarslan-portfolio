"""Capture the artist's current public Adobe portfolio as independent static pages.
Requires beautifulsoup4. Assets remain on the artist's CDN; the original Adobe font
kit is loaded unmodified. No font binaries, analytics or original application JS.
"""
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.request import urlopen
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor
import json,datetime
ROOT=Path(__file__).resolve().parents[1]
slugs=[p['slug'] for p in json.loads((ROOT/'content/archive-inventory.json').read_text())['pages']]
known=set(slugs)
def capture(slug):
    cached=Path('/tmp/kerim-'+('live' if slug=='index' else slug)+'.html')
    raw=cached.read_text() if cached.exists() else urlopen('https://www.kerimarslan.com.tr/'+('' if slug=='index' else slug),timeout=40).read().decode()
    soup=BeautifulSoup(raw,'html.parser')
    for script in list(soup.find_all('script')):
        if 'use.typekit.net' not in script.get('src',''):script.decompose()
        else:script['src']='https:'+script['src'] if script['src'].startswith('//') else script['src']
    for tag in list(soup.select('link[rel="canonical"]')):tag.decompose()
    for link in soup.select('link[rel="stylesheet"]'):
        link['href']='assets/live/main.css' if '/dist/css/main.css' in link['href'] else 'assets/live/theme.css'
    meta=soup.new_tag('meta',attrs={'name':'robots','content':'noindex,nofollow'});soup.head.append(meta)
    soup.html['lang']='en'
    soup.body['class']=[c for c in soup.body.get('class',[]) if c!='transition-enabled']+['portfolio-static']
    for tag in soup.find_all(True):
        for attr in list(tag.attrs):
            if attr.startswith('data-hover-hint') or attr.startswith('on') and attr!='onload':del tag[attr]
        # BeautifulSoup's html.parser lowercases SVG case-sensitive attributes.
        for lower,proper in [('viewbox','viewBox'),('preserveaspectratio','preserveAspectRatio')]:
            if lower in tag.attrs:tag[proper]=tag.attrs.pop(lower)
    for a in soup.find_all('a',href=True):
        href=a['href'];u=urlsplit(href)
        if href.startswith('/') or u.netloc in ['kerimarslan.myportfolio.com','kerimarslan.com.tr','www.kerimarslan.com.tr']:
            path=u.path.strip('/')
            if not path or path in known:a['href']=('index' if not path else path)+'.html'+('#'+u.fragment if u.fragment else '')
        if a.get('target')=='_blank':a['rel']='noopener noreferrer'
        if a.find('svg') and not a.get('aria-label'):
            domain=urlsplit(a['href']).netloc
            a['aria-label']=next((label for match,label in [('twitter','X'),('behance','Behance'),('linkedin','LinkedIn'),('instagram','Instagram'),('tiktok','TikTok'),('vimeo','Vimeo')] if match in domain),'Back to top')
    for i,im in enumerate(soup.find_all('img')):
        if im.get('data-src'):im['src']=im['data-src']
        if im.get('data-srcset'):im['srcset']=im['data-srcset'].strip(',')
        if im.get('data-sizes'):im['sizes']=im['data-sizes']
        im['class']=[c for c in im.get('class',[]) if c!='js-lazy']+['image-loaded']
        im['loading']='eager' if i==0 else 'lazy';im['decoding']='async'
        if im.get('height')=='0':del im['height']
        if im.has_attr('style'):im['style']=';'.join(p for p in im['style'].split(';') if not any(x in p for x in ['padding-bottom','height: 0','height:0']))
        if not im.get('alt'):im['alt']=im.find_parent('a').get_text(' ',strip=True) if im.find_parent('a') else ''
    for f in soup.find_all('iframe'):
        if f.get('data-src'):f['src']=f['data-src']
        f['loading']='lazy';f['title']=f.get('title') or 'Project film';f['allowfullscreen']=''
    for t in soup.select('.js-responsive-nav .close-responsive-click-area,.hamburger-click-area'):
        t['role']='button';t['tabindex']='0';t['aria-label']='Close menu' if 'close-responsive-click-area' in t.get('class',[]) else 'Open menu';t['aria-expanded']='false'
    for f in soup.select('form.contact-form'):
        for inp in f.select('input,textarea'):
            inp['id']=inp.get('name');inp['maxlength']='5000' if inp.name=='textarea' else '200'
        if f.select_one('[name="email"]'):f.select_one('[name="email"]')['type']='email'
        old=f.select_one('.js-submit');btn=soup.new_tag('button',attrs={'type':'submit','class':'submit-button'});btn.string='Open email draft';old.replace_with(btn)
        note=soup.new_tag('p',attrs={'class':'contact-delivery-note'});note.string='Opens your email app to send your message to mail@kerimarslan.com.tr.';f.append(note)
        for success in soup.select('.form-success'):success.decompose()
    footer=soup.select_one('.site-footer')
    if footer:
        link=soup.new_tag('a',href='office.html',attrs={'class':'office-entry'});link.string='Office';footer.append(link)
    css=soup.new_tag('link',rel='stylesheet',href='assets/live/compat.css?v=r16');soup.head.append(css)
    js=soup.new_tag('script',src='assets/live/compat.js?v=r16',defer='');soup.head.append(js)
    if slug=='studio':
        cover=soup.select_one('a.project-cover[href="patek-philippe.html"] .cover-normal')
        if cover:
            v=soup.new_tag('video',attrs={'class':'patek-motion','muted':'','loop':'','playsinline':'','preload':'none','aria-hidden':'true','data-desktop':'assets/motion/patek-philippe-wide.mp4','data-mobile':'assets/motion/patek-philippe-mobile.mp4'})
            cover.append(v)
    (ROOT/(slug+'.html')).write_text(str(soup))
    return {'slug':slug,'source':'https://www.kerimarslan.com.tr/'+('' if slug=='index' else slug),'images':len(soup.find_all('img'))}
if __name__=='__main__':
    with ThreadPoolExecutor(6) as pool:pages=list(pool.map(capture,slugs))
    (ROOT/'content/live-snapshot.json').write_text(json.dumps({'captured_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pages':pages},ensure_ascii=False,indent=2))
    print('Captured',len(pages),'pages from the current public site.')
