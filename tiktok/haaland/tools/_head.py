"""Generate the HyperFrames project for the Como video from words.json (voice timings).

Run from the project folder:  python3 tools/build.py
"""
import json, re, random

VO = 0.3          # voice offset in the video timeline
DUR = 60.5
W = json.load(open('words.json'))
T = lambda i: round(W[i]['s'] + VO, 2)      # video time of word i

BASE = '''
    :root { --navy:#060A17; --ink:#ffffff; --volt:#D7FF3A; --blue:#3C7BFF; --red:#FF3D3D; --muted:rgba(255,255,255,.62); }
    #root { position:absolute; inset:0; overflow:hidden; font-family:"Inter"; color:var(--ink); }
    .cam { position:absolute; inset:0; }
    .kicker { position:absolute; left:120px; font-family:"Oswald"; font-weight:700; font-size:38px; letter-spacing:.2em; color:var(--volt); text-transform:uppercase; }
    .huge { position:absolute; font-family:"League Gothic"; line-height:.86; text-transform:uppercase; color:var(--ink); }
    .glass { position:absolute; background:linear-gradient(135deg, rgba(255,255,255,.12), rgba(255,255,255,.04)); border:2px solid rgba(255,255,255,.16); border-radius:28px; box-shadow:0 40px 80px rgba(0,0,0,.45); }
    .photo { position:absolute; left:-80px; top:0; width:1240px; height:1920px; object-fit:cover; }
    .shade { position:absolute; inset:0; background:linear-gradient(180deg, rgba(6,10,23,.55) 0%, rgba(6,10,23,.25) 35%, rgba(6,10,23,.85) 62%, #060A17 78%); }
'''

def scene(cid, css, html, js, photo=False):
    return f'''<template>
  <style>{BASE}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
    <div class="cam" id="{cid}-cam" data-layout-allow-overflow>
{html}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
'''

SC = []  # (id, start, end)
def add(cid, start, end, content):
    SC.append((cid, start, end))
    open(f'compositions/{cid}.html', 'w').write(content)

# ---------------------------------------------------------------- background (whole film)
rnd = random.Random(1907)
parts = ''.join(
    f'<div class="pt" id="bg-p{i}" style="left:{rnd.randint(0,1080)}px; top:{rnd.randint(0,1920)}px; width:{s}px; height:{s}px; opacity:{rnd.uniform(.15,.5):.2f}"></div>'
    for i, s in enumerate([rnd.choice([4, 6, 8, 12, 18]) for _ in range(34)]))
bg = scene('bg', '''
    #root { background: radial-gradient(130% 80% at 50% 30%, #101B3F 0%, #060A17 60%, #03050C 100%); }
    .persp { position:absolute; inset:0; perspective:900px; perspective-origin:50% 30%; }
    .plane { position:absolute; left:-460px; top:700px; width:2000px; height:3200px;
             background: repeating-linear-gradient(0deg, rgba(60,123,255,.10) 0 160px, rgba(60,123,255,.04) 160px 320px); }
    .line { position:absolute; background:rgba(255,255,255,.16); }
    .circ { position:absolute; left:700px; top:1100px; width:600px; height:600px; border:6px solid rgba(255,255,255,.16); border-radius:50%; }
    .box { position:absolute; left:600px; width:800px; height:420px; border:6px solid rgba(255,255,255,.14); }
    .pt { position:absolute; border-radius:50%; background:#cfe0ff; }
    .sweep { position:absolute; left:-900px; top:-300px; width:700px; height:2600px; background:linear-gradient(90deg, transparent, rgba(215,255,58,.07), transparent); }
    .flare { position:absolute; width:900px; height:900px; border-radius:50%; background:radial-gradient(circle, rgba(170,200,255,.22), transparent 60%); }
    .brand { position:absolute; left:40px; top:1500px; font-family:"Oswald"; font-weight:700; font-size:26px; letter-spacing:.5em; color:rgba(255,255,255,.18); }
''', f'''
      <div class="persp" data-layout-ignore><div class="plane" id="bg-plane">
        <div class="line" style="left:0;right:0;top:1400px;height:6px"></div>
        <div class="circ"></div>
        <div class="box" style="top:0"></div><div class="box" style="top:2780px"></div>
        <div class="line" style="left:0;top:0;bottom:0;width:6px"></div><div class="line" style="right:0;top:0;bottom:0;width:6px"></div>
      </div></div>
      <div class="flare" id="bg-f1" style="left:-420px; top:-380px" data-layout-ignore></div>
      <div class="flare" id="bg-f2" style="left:620px; top:-420px" data-layout-ignore></div>
      <div data-layout-ignore>{parts}</div>
      <div class="sweep" id="bg-sweep" data-layout-ignore></div>
''', f'''
    tl.fromTo("#bg-plane", {{ rotationX: 66, rotationZ: -4, y: 0 }}, {{ rotationX: 62, rotationZ: 4, y: -900, duration: {DUR}, ease: "none" }}, 0);
    tl.fromTo("#bg-f1", {{ opacity: .6, scale: 1 }}, {{ opacity: 1, scale: 1.15, duration: 3, yoyo: true, repeat: 19, ease: "sine.inOut" }}, 0);
    tl.fromTo("#bg-f2", {{ opacity: 1, scale: 1.1 }}, {{ opacity: .55, scale: 1, duration: 3.5, yoyo: true, repeat: 16, ease: "sine.inOut" }}, 0);
    tl.fromTo("#bg-sweep", {{ x: 0, rotation: 18 }}, {{ x: 2600, rotation: 18, duration: 7, repeat: 8, ease: "power1.inOut" }}, 0);
    document.querySelectorAll(".pt").forEach((p, i) => {{
      const sp = 60 + (i % 5) * 70;
      tl.fromTo(p, {{ y: 0 }}, {{ y: -sp * {DUR} / 10, duration: {DUR}, ease: "none" }}, 0);
    }});
''')
open('compositions/bg.html', 'w').write(bg)

