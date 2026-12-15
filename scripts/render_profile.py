#!/usr/bin/env python3
"""Render the terminal card. No third-party packages required."""
import os, json, urllib.request, urllib.error, math, random
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
USER='Anirudh071006'
# The original spider drawing uses binary characters on a 43 x 27 character grid.
# Coordinates are in character-cell units; all eight legs are independently mirrored.
W,H=45,27
legs=[([(20,11),(12,7),(10,3),(14,0)],1.35), ([(20,12),(7,10),(3,5),(4,2)],1.25), ([(20,13),(7,15),(2,19),(5,24)],1.30), ([(20,14),(13,18),(12,24),(16,26)],1.45)]
def seg(x,y,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)))
    return math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)
def body(x,y):
    d=abs(x-22)
    if (d/4.7)**2+((y-8.9)/4.0)**2<=1: return True
    if (d/3.4)**2+((y-13.0)/3.1)**2<=1: return True
    if (d/5.7)**2+((y-19.2)/6.2)**2<=1: return True
    x=min(x,44-x)
    for path,r in legs:
        for i,(a,b) in enumerate(zip(path,path[1:])):
            if seg(x,y,a,b)<r*(.70 if i==2 else 1):return True
    return False
random.seed(7)
art=[''.join(random.choice('01') if body(x,y) else ' ' for x in range(W)) for y in range(H)]
def api(path):
    headers={'Accept':'application/vnd.github+json','User-Agent':'anirudh-terminal-profile'}
    if os.getenv('GH_TOKEN'):headers['Authorization']='Bearer '+os.environ['GH_TOKEN']
    with urllib.request.urlopen(urllib.request.Request('https://api.github.com'+path,headers=headers),timeout=25) as r:return json.load(r)
def get_stats():
    u=api('/users/'+USER); repos=[]
    for i in range(1,11):
        batch=api(f'/users/{USER}/repos?type=owner&per_page=100&page={i}'); repos+=batch
        if len(batch)<100:break
    return str(u['public_repos']),str(u['followers']),str(sum(x['stargazers_count'] for x in repos if not x['fork']))
# Offline default never makes up statistics. Scheduled runs update from the public API.
stats=('not synced','not synced','not synced')
if os.getenv('SYNC_STATS')=='1':stats=get_stats()
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="550" viewBox="0 0 1000 550" role="img" aria-labelledby="title desc">','<title id="title">Anirudh — developer terminal</title><desc id="desc">Binary spider ASCII art alongside developer information and public GitHub statistics.</desc>', '<rect x="1" y="1" width="998" height="548" rx="14" fill="#0d1117" stroke="#30363d"/>','<rect x="2" y="2" width="996" height="42" rx="12" fill="#161b22"/>','<path d="M2 44H998" stroke="#30363d"/>']
for x,c in [(22,'#e35e67'),(41,'#c6a362'),(60,'#6c987c')]:parts.append(f'<circle cx="{x}" cy="22" r="5" fill="{c}"/>')
def txt(x,y,s,fill='#d9e1ea',size=15,weight='normal',anchor='start'):
    parts.append(f'<text x="{x}" y="{y}" fill="{fill}" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" xml:space="preserve">{escape(s)}</text>')
txt(500,27,'anirudh@github: ~', '#8b949e',14,anchor='middle')
# Delicate corner-web, kept outside the text region.
for theta in [0,math.pi/10,math.pi/5,3*math.pi/10,2*math.pi/5,math.pi/2]:
    parts.append(f'<path d="M20 65 L{20+85*math.cos(theta):.1f} {65+85*math.sin(theta):.1f}" stroke="#222b35" fill="none"/>')
for r in (20,37,54,70):parts.append(f'<path d="M{20+r} 65 A{r} {r} 0 0 1 20 {65+r}" stroke="#222b35" fill="none"/>')
for y,line in enumerate(art):txt(23,83+y*15.2,line,'#dce2eb' if y<16 else '#aeb9c9',13.1)
txt(198,515,'[ 0101 / BUILD. CONNECT. EVOLVE. ]','#8b949e',10,anchor='middle')
parts.append('<path d="M395 69V522" stroke="#30363d" stroke-dasharray="3 6"/>')
x=418; y=82
txt(x,y,'Anirudh','#f0f6fc',21,'bold');txt(x+95,y,'@github','#dc6671',18,'bold');y+=25
txt(x,y,'─'*48,'#58616c',15);y+=23
for key,val in [('Role','Android Developer · CSE (AI)'),('Education','B.Tech undergraduate'),('OS','Windows / Android'),('IDE','Android Studio'),('Languages','Kotlin, Python, JavaScript'),('Mobile','Compose, Hilt, Room, WorkManager'),('AI','Gemini, PyTorch, ExecuTorch'),('Backend','Firebase, FastAPI, MERN projects')]:
    txt(x,y,key.ljust(13,'.')+':','#dc6671',14,'bold');txt(x+132,y,val,'#dce2eb',14);y+=21
# blocks of terminal fields
for heading,rows in [('CURRENT WORK',[('Flagship','DroidMind'),('Team work','PlantCareAI / ShwaasAI'),('Research','Code-model vulnerability detection'),('Leadership','KRIVA · Vice President')]),('GITHUB / PUBLIC',[('Repositories',stats[0]),('Followers',stats[1]),('Stars earned',stats[2])])]:
    y+=8;txt(x,y,heading,'#f0f6fc',13,'bold');y+=20
    for key,val in rows:
        txt(x,y,key.ljust(13,'.')+':','#dc6671',14,'bold');txt(x+132,y,val,'#dce2eb',14);y+=20
# footer and terminal palette
for i,c in enumerate(['#30363d','#8b949e','#e6edf3','#dc6671','#9f4650','#bba0a5']):parts.append(f'<rect x="{x+20*i}" y="{y+4}" width="17" height="12" rx="2" fill="{c}"/>')
txt(x+135,y+15,'$ keep building_','#8b949e',12)
parts.append('</svg>')
(ROOT/'terminal.svg').write_text('\n'.join(parts),encoding='utf-8')
