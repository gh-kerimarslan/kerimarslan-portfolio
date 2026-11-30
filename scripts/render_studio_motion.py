"""Render deterministic 4 s light sweeps over the artist's photographs.

Requires Pillow, NumPy and ffmpeg. No generative reconstruction, displacement,
upscaling, invented product details or production-model credits. Output is a
composited lighting study, not camera footage. Sources and framing are recorded
in content/studio-motion.json. Pass --cache to reuse source downloads.
"""
from pathlib import Path
import argparse,json,urllib.request,subprocess,concurrent.futures
from PIL import Image,ImageOps
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--cache',type=Path,required=True);parser.add_argument('--workers',type=int,default=2);parser.add_argument('--slugs',nargs='*');args=parser.parse_args()
OUT=ROOT/'assets/motion';OUT.mkdir(exist_ok=True);args.cache.mkdir(exist_ok=True)
config=json.loads((ROOT/'content/studio-motion.json').read_text())
def render(job):
 slug,orientation,settings=job;local=args.cache/settings['cache_file']
 if not local.exists():urllib.request.urlretrieve(settings['source'],local)
 im=Image.open(local).convert('RGB');size=tuple(settings['size']);w,h=size
 if settings.get('crop'):im=im.crop(tuple(settings['crop']))
 assert w<=im.width and h<=im.height,(slug,orientation,im.size,size)
 im=ImageOps.fit(im,size,Image.Resampling.LANCZOS,centering=tuple(settings.get('centering',[.5,.5])))
 im.save(OUT/f'{slug}-{orientation}.webp',quality=92,method=6)
 a=np.asarray(im,dtype=np.float32)/255;Y,X=np.mgrid[:h,:w].astype(np.float32);x=X/w;y=Y/h
 cfg=settings['light'];mode=cfg['mode'];cx,cy=cfg.get('centre',[.5,.5]);rx,ry=cfg.get('radius',[.3,.4])
 radius=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2)
 mask=np.clip((1.05-radius)/.13,0,1);mask=mask*mask*(3-2*mask)
 luminance=a.mean(2);chroma=a.max(2)-a.min(2)
 if mode=='metal':mask*=np.clip(1-chroma*2.7,0,1)
 elif mode=='gold':
  background=(a[:,:10].mean(1)+a[:,-10:].mean(1))/2
  distance=np.sqrt(((a-background[:,None,:])**2).sum(2))
  mask*=np.clip((distance-.035)/.12,0,1)
 elif mode=='sculpture':mask=np.clip((.94-luminance)*3,0,1)
 elif mode=='fabric':mask=np.clip((luminance-.42)*4,0,1)
 elif mode=='gallery':mask=np.ones((h,w),np.float32)
 colour=np.array(cfg.get('colour',[.9,.95,1]),np.float32)
 target=OUT/f'{slug}-{orientation}.mp4'
 proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-an','-c:v','libx264','-preset','medium','-threads','2','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(target)],stdin=subprocess.PIPE)
 for n in range(96):
  t=n/95;fade=np.clip(t/.18,0,1)*np.clip((1-t)/.18,0,1);fade=fade*fade*(3-2*fade)
  pos=cfg.get('start',.12)+cfg.get('travel',.76)*(t*t*(3-2*t))
  axis=x-cfg.get('angle',.18)*(y-.5)-pos
  broad=np.exp(-.5*(axis/cfg.get('width',.075))**2)
  edge=np.exp(-.5*((axis+.055)/.018)**2)
  opacity=(cfg.get('strength',.30)*broad+cfg.get('edge',.07)*edge)*mask*fade
  rgb=1-(1-a)*(1-opacity[...,None]*colour)
  if mode=='glass':
   outer=np.sqrt(((x-cx)/(rx*1.23))**2+((y-cy)/(ry*1.24))**2)
   metal=np.clip((1.04-outer)/.07,0,1)*(1-np.clip((1.03-radius)/.07,0,1))
   glint=(.24*broad+.12*edge)*metal*fade
   rgb=1-(1-rgb)*(1-glint[...,None]*.85)
  if mode=='fabric':rgb*=1-(.09*np.exp(-.5*((axis+.12)/.13)**2)*mask*fade)[...,None]
  rgb=np.clip(np.rint(rgb*255),0,255).astype('uint8');proc.stdin.write(rgb.tobytes())
  if n in [0,48,95]:Image.fromarray(rgb).save(args.cache/f'{slug}-{orientation}-{n}.jpg',quality=94)
 proc.stdin.close();assert proc.wait()==0
 return {'slug':slug,'orientation':orientation,'bytes':target.stat().st_size,'size':size}
jobs=[(p['slug'],o,p[o]) for p in config if not args.slugs or p['slug'] in args.slugs for o in ['wide','mobile']]
with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
 for result in pool.map(render,jobs):print(json.dumps(result),flush=True)
