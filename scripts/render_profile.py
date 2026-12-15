#!/usr/bin/env python3
"""Render the terminal card. No third-party packages required."""
import os, json, urllib.request, urllib.error, math, random
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
USER='Anirudh071006'
# Binary portrait matrices sampled from the two provided artwork images.
# Both matrices contain brightness levels; the displayed glyphs are genuine 0s and 1s.
import base64, zlib
W,H=76,77
FACE_DATA='eNrVWNm2pCAQozb//5OnkgIFW+1lHuaM99xebAmpLRS09l9egkvNTPEmv2E0IHhiqEe+mbub4uuXQKo5NPofQBIULxF41y/YqXNkUhCFdfhkFsQ0J1yifcBPcxB8kyYqXYVLuteSFyjXE+/AMKdzbHLCpx0Kg3nPtSVmwjXTRzeJBUeU060zK8/nF6AjAoKAqD/FQbR8QphEEEAmWv8ReWH1gABe3OXeVYhZZQApIbu68wkIbHDL58hd45ZYoijDGMWo+5wuAxcpdvmbgLeW824ygQ/3pMhAWlEqx+lha7oijTXMcoMVmFiLhxCniFQMZUBxWrLLlNUe6ZPbxBEwpW3ILiSYnApTd7yEyav1x9saUElaDJG2iUPBM7DloYlepZzNM/QL0eGQCnkmNbzBpIx68aruyVZgOQt2ydocGMkVtkmZg8rbYtv4vyXclngbBh5g3SsUkDVL+4yV5yADnMJLnP4FwqG7BxAsWppx3Wcw1A6fUdAOAlxd5GaVacq8QTbm+5Rb8BewxK043GFtsLMKfS8Mn8GYLQZ8zSdvgQZY0Gcy9Bdl1Q4JYu7lHfV4RBqAzKrd0rbID0pFujI9g1UQEDsyy6AZIaey1sz79BVE5yNisJPegmKeJCIpleXxHgvUzDtW5jVHztKVM5QEvKeFJ1x7YpixAOYySuclVY3PfA9AOh02tpOKgBiK3987anxy6gjHzWB4L6wHUlx2uebWhAHZEevaNmEJjJRLKNY3FYIV4zH8UG2CHFgy+g/YbeROcUGaxTDLnQvdaSYCTFhDw/vdQqpSg1Z7QVlpdqnZHuhicAUFfWwJ1WuEQbJOhSY6l5EU37DCotFyjZV1EMMmrj/53zlw3czRibjFcGtkoXRLD4eNzyp4yHJeLFa2FUCFMHyo11GwohvlZ3H+Duaknq8GT8fuG4r+2feZ+6m3utq4fyENrhXRx0+1vL0oZAinvrRR5lo8cuL+km3xl7QbrE8uvfd9+vK7y2zltRD7EiubprONf4G12vg3WLb4qy1YLzpRSZH5eC1GK9Zqo/lZspBxlWx2IYuIo93wMr0W0ev111FnR6621V92dhikrBZ9Lbi9ElBTuaJuLrdYvpqIvUHHKkHWoYjc5YieoziJzqGdnHf6ngXFfVAvjhQxdvkXWAPM21jTSGSXiajeEB7iChrsInOROKv9hGXS/WIV1L5SoO9LJsptifJGdTKLSJwCmV1UiSk2KeiiInbtixLGqG3amZa0s43cnWFrx9m7mM4KVvpWO6zm7RJrSrGSVH9ec73vRB6x4DJ7bVhjwWJjuEJd2Fh9qE8LRHCjFxNU0nZdV0aRdsWrghnd07OjRgQ0CzGT+iMsUNuXs5dGFenPhLVroN4Oz2CM5rmxZ6ahJ8Ji53ILtjBjmDJZp31H1EEFexvGxuUebMGKYObnGh429lW1lycpYNktq9VKdre1M2ILxc6kNnc6ouIPWDMzOge9ttT+Ufsmkccd1Fn8/AB1wEEB6eixeNaGRXhOwCSpw44nXn2k7TLPcw1uwHlYFKOtYCB0DHigxaY9xuU8cTI2hNNNnoHI88EZY9BqL1PNVp1+9E1lIXlty7stT0do1VaDGrNr7Ldr3dhJtTe0entOQK2UnLFG/7lvNd6iDdpShtVSO1we4/TiI6QZsc7NRpNanLR9ATLHQSvzK3hWB4+d1g/noY1LG3ty7Uhjol/OV1s/oBph/vmk9t8dEv8BqXM4pg=='
MASK_DATA='eNrVWOua6yYQY7gkgPf9n7eSZsB2usk5u3/61afdJAZkjebCmJT+l5fxyqWUzA/7HUYiQgVGrg0fpdZaMn/+EChnLG3xjyAA5Z/W+Jl/wC5XrQQFy7SO30ppwixVcED7C34Zi6gNTMySipeFauBFyj7jT2B8ZtVacOK3DcXFuldzAibgUskfZbLStMJFL8HMlccPotMDRofk+skPll0TwQDBCAm0GGRcFJ9ghLda7b1U9JlHgCgxukJ8ARKb3DBP3HN7SwwoWW5szig0l2TkYs4OY0be2cV7EwmaHEEBRxan5MLl01ZIAWMLn/IGq/HB2XmYcJyI+9AWlB4rdgjZHJ5+kc0qHZZlG6OLAWYviZk3HmBwpZie7g410JKLcjo5bK30d0XaxvZsvzwhLnpHa9zlCGrFlachc0qJXUu+2EqsqoS9RS0WNnClbbbqTFwd1xx98JpbxrWq5Cgg9yiNJ9rOv2fvowvkIM6cg5hl1wkKmt1S+HU/oTB3si2NzMimBxvHIpD4rYn8MBYOxc8ltqiXpghnOMzEYkDM4+vgF/E6MNA90Xdi1CuYoqUUjSXpI7RJwOMAAD/mdHyMdcGs+su0SmcJUuwR3vqTk13sOckH19cYunHghrCEti1Nt/LDVDGim4uNVbyo2QwsCd+dHNFWRtWij0taZ8Q9DQ295/GkjUN6LSzAQK05RbKHWqyYLyUCxVJjjnVEGAw3cfM6nBp5UbTkgV+UcpfSZcwpd2FY05cfA2vonobIOQ3zAinfX9MI4jFcbIYkYd70SPia/j3CjeNU1iM/vVQREpN7n3MH6PT/aVLwWkD8j3JYrLuC8TOwzM6nO7OIVfw4+lxPYf7YRMyWyLcLliUVG6WHhwH/HExChFj/ovsQtO7C2T3sAUnpN5at/oN2Z6rGX+51mubh5n7sdC6jwcsYZiF17HLtZgZG9hxYjLMwcOulSIjUZg1Pedx5nVAEwLzk5Q46qE5ETByBBU4aZqMgrO9pccYYJWmDVFMC7DO+mN60jtULmx56gFRQGh8Puwu2vucurKZuwZih3aPTgUZP3ODYTDya82rqDG7ib7DJjbQ9HpiLChRgcBzrTX+Kq4Y5nvOYeHC+27h/5AO1omgyLj4STpgrd9S0xGBr4D0mfuU3NuajlxOLdmACw2JOn0TzfKxawVPaTa+biXkOhMaaj4sBnFSxvHzuAVZ0JO577TF5Dsh0LoEsBINa3NjbyRi6Jrg433ldiGVisfrAT2sRCpEinw3TNpBQRssx8zXATiwkn7GJqe537oDYeebhRqJLaO5ChjKkv/NKdywkTFeGK1OIBB/Oqb3D22HvZU2Fp930Slcsbpy+LcQYa5Tvj5PluYe4CSVVUVfL452NVktT0hikTrG3EQr1K3Jb25lqdEeGEau84QWs4+i+M0aFVhlbWNyGIs1lYymXWE32auPcBVqbo/Za1UPKJlaMkOH/EHDV3mJlNSBBjM8+ojdR8Pe4F/3Bao7ve8d2ZG7Tt9i5epMnlx/aLo4eZWx+wlpgeC+Zvc8tiKrEwtINGcc4gWuy/avaX7EQ874zq4p68+a10HeN2LeFer50OdaLI40NimpWXyV1nFi0krfRLz4nS1D5zsSzVAAru5dka7QqbuN4Evw5VtNU07dYl7pTAmv07VHW6Kl+dcYm161bNvuM5ZuG9dX2djbAQyVa8RaUz5eR9zZq6y7Rs/aZtCN2O559xPY4ol8t5R2tq+VF/hGNp9KPSvu3kWakfml/hWV5deXR08h/I/oClghWp0f5Hija4RNMvcfTFaM3I7WlIesba2K1t2A3ZlUvjKAg7138iEqj14N2x7JPWK3F6wCF8tY8hNIpCLHKW1Z3K7FJcAfK3vBsPwoL+75vax+wrsx858jrjQ0d4NNzLrt9D7Yc+QPUCQczHt6gxI2+7/uIj6ZPvAKLS/ho2FHixXXLpMaFpHkEEAs+0FLT3tZVRaboyOly08P+88GZfIA+iy2dTGl++lG3Trzjr+Vhy6cjNG+rSY3WPLy3E/DDRff35D/QivZcgNlddsXyPkov1/YHH15c4AcWpS46W/K2Ti/+CumK6OdmoVtwyukHIFc/6KAjgqEVP3gMWr84DyWcnz/y6Cal3Rn97nw1xQHVcvOvT2r/u0PifwCXCEga'
PALETTE=['#0d1117', '#344352', '#4f667b', '#738ca1', '#9bb2c5', '#c8d8e5', '#edf4fb', '#501d2d', '#792638', '#a63144', '#d54959', '#f46b72', '#ff9a9c']
FACE=zlib.decompress(base64.b64decode(FACE_DATA))
MASK=zlib.decompress(base64.b64decode(MASK_DATA))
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
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="550" viewBox="0 0 1000 550" role="img" aria-labelledby="title desc">','<title id="title">Anirudh — developer terminal</title><desc id="desc">Binary portrait with a nose-centered radial mask transformation, developer information and public GitHub statistics.</desc>', '<rect x="1" y="1" width="998" height="548" rx="14" fill="#0d1117" stroke="#30363d"/>','<rect x="2" y="2" width="996" height="42" rx="12" fill="#161b22"/>','<path d="M2 44H998" stroke="#30363d"/>']
for x,c in [(22,'#e35e67'),(41,'#c6a362'),(60,'#6c987c')]:parts.append(f'<circle cx="{x}" cy="22" r="5" fill="{c}"/>')
def txt(x,y,s,fill='#d9e1ea',size=15,weight='normal',anchor='start'):
    parts.append(f'<text x="{x}" y="{y}" fill="{fill}" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" xml:space="preserve">{escape(s)}</text>')
txt(500,27,'anirudh@github: ~', '#8b949e',14,anchor='middle')
# Delicate corner-web, kept outside the text region.
for theta in [0,math.pi/10,math.pi/5,3*math.pi/10,2*math.pi/5,math.pi/2]:
    parts.append(f'<path d="M20 65 L{20+85*math.cos(theta):.1f} {65+85*math.sin(theta):.1f}" stroke="#222b35" fill="none"/>')
for r in (20,37,54,70):parts.append(f'<path d="M{20+r} 65 A{r} {r} 0 0 1 20 {65+r}" stroke="#222b35" fill="none"/>')
# Organic radial activation from the tip of the nose. Each small group of
# binary cells changes independently; there is no moving horizontal scan line.
DURATION=12.0
RINGS=24
NOSE_X,NOSE_Y=38.0,43.0
rng=random.Random(407)
distances=[]
for row in range(H):
    for col in range(W):
        dx=(col-NOSE_X)*4.50
        dy=(row-NOSE_Y)*5.35
        d=math.hypot(dx,dy)
        angle=math.atan2(dy,dx)
        # Uneven branching wave, with a quiet central seed.
        perturb=min(d/20.0,1.0)*(5.0*math.sin(5*angle)+3.0*math.cos(9*angle)+rng.uniform(-4,4))
        distances.append(max(0,d+perturb))
maxdist=max(d for d,f,m in zip(distances,FACE,MASK) if f or m)
rings=[min(RINGS-1,int(d/maxdist*RINGS)) for d in distances]
glyph_rng=random.Random(507)
glyphs=[glyph_rng.choice('01') for _ in range(W*H)]
noise_rng=random.Random(821)
noise_glyphs=[noise_rng.choice('01') for _ in range(W*H)]

def ring_times(ring):
    # Face holds, mask expands from center, holds, then retracts toward nose.
    u=ring/(RINGS-1)
    arrive=2.65+u*2.35
    depart=8.0+(1-u)*2.25
    return (0,arrive,arrive+.23,depart,depart+.23,DURATION)

def animate(values,times,discrete=False):
    ts=';'.join(f'{v/DURATION:.6f}' for v in times)
    return f'<animate attributeName="opacity" values="{values}" keyTimes="{ts}" dur="{DURATION:g}s" repeatCount="indefinite"'+(' calcMode="discrete"' if discrete else '')+'/>'

def binary_ring(grid, ring, digits):
    # Use exact cell locations, with no background or solid fill over artwork.
    for row in range(H):
        offset=row*W
        for level in range(1,len(PALETTE)):
            cols=[col for col in range(W) if rings[offset+col]==ring and grid[offset+col]==level]
            if not cols: continue
            a,b=cols[0],cols[-1]
            colset=set(cols)
            line=''.join(digits[offset+col] if col in colset else ' ' for col in range(a,b+1))
            parts.append(f'<text x="{27+a*4.50:.2f}" y="{78+row*5.35:.1f}" fill="{PALETTE[level]}" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="5.8" textLength="{len(line)*4.50:.2f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{line}</text>')

# An active cell briefly flickers crimson before settling into the mask.
# The slight scatter in arrival times makes the spreading edge look like
# individual nanotech particles rather than a hard geometric wipe.
noise=bytes(11 if f!=m and (f or m) else 0 for f,m in zip(FACE,MASK))
for ring in range(RINGS):
    times=ring_times(ring)
    parts.append('<g opacity="1">')
    parts.append(animate('1;1;0;0;1;1',times))
    binary_ring(FACE,ring,glyphs)
    parts.append('</g>')
    parts.append('<g opacity="0">')
    parts.append(animate('0;0;1;1;0;0',times))
    binary_ring(MASK,ring,glyphs)
    parts.append('</g>')
    a,b=times[1],times[3]
    flash_times=(0,a,a+.07,a+.23,b,b+.07,b+.23,DURATION)
    parts.append('<g opacity="0">')
    parts.append(animate('0;0;0.86;0;0;0.72;0;0',flash_times))
    binary_ring(noise,ring,noise_glyphs)
    parts.append('</g>')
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
