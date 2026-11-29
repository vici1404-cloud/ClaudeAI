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

# ---------------------------------------------------------------- S1 hook
s, e = 0.0, 2.85
add('hook', s, e, scene('hook', '''
    #hook-photo { opacity:.55; }
    #hook-k { top:330px; color:var(--muted); }
    #hook-stamp { left:110px; top:400px; font-size:250px; color:var(--red); padding:10px 34px 0; border:12px solid var(--red); border-radius:18px; }
    #hook-to { position:absolute; left:120px; top:720px; font-family:"Oswald"; font-weight:700; font-size:44px; letter-spacing:.2em; color:var(--muted); }
    #hook-now { left:120px; top:790px; font-size:118px; color:var(--volt); }
''', '''
      <img class="photo" id="hook-photo" src="assets/img/stadium.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="hook-k">2017</div>
      <div class="huge" id="hook-stamp">Bankrupt</div>
      <div id="hook-to">2026</div>
      <div class="huge" id="hook-now">3rd in the<br>Champions League</div>
''', f'''
    tl.fromTo("#hook-photo", {{ scale: 1.15, x: 0 }}, {{ scale: 1.25, x: -40, duration: 3, ease: "none" }}, 0);
    tl.fromTo("#hook-stamp", {{ rotation: -6, scale: 1 }}, {{ rotation: -6, scale: 1.03, duration: {T(6)-0.13:.2f}, ease: "none" }}, 0);
    tl.fromTo("#hook-stamp", {{ scale: 1.45, opacity: .4 }}, {{ scale: 1, opacity: 1, duration: .22, ease: "power4.in", immediateRender: false }}, {T(6)-0.12});
    tl.fromTo("#hook-cam", {{ x: 0, y: 0 }}, {{ x: 10, y: -8, duration: .05, yoyo: true, repeat: 5, ease: "none" }}, {T(6)+0.1});
    tl.fromTo("#hook-now", {{ opacity: .9, y: 0 }}, {{ opacity: 1, y: -6, duration: 2.8, ease: "none" }}, 0);
'''))

# ---------------------------------------------------------------- S2 table
s, e = 2.85, 7.95
rows = [('1', 'Real Madrid', '15', T(9)), ('2', 'Paris Saint-Germain', '12', T(12)), ('3', '? ? ? ? ?', '12', T(14))]
rh = ''.join(f'''
        <div class="row" id="tab-r{i}" style="top:{i*150}px"><b>{p}</b><span class="nm" id="tab-n{i}">{n}</span><i>{pt}</i></div>''' for i, (p, n, pt, _) in enumerate(rows))
rh += ''.join(f'<div class="row ghost" style="top:{(3+k)*150}px"><b>{4+k}</b><span class="bar"></span><i></i></div>' for k in range(2))
js = ''.join(f'''
    tl.fromTo("#tab-r{i}", {{ opacity: 0, x: 120 }}, {{ opacity: 1, x: 0, duration: .35, ease: "power3.out" }}, {t - s - 0.15:.2f});''' for i, (_, _, _, t) in enumerate(rows))
add('table', s, e, scene('table', '''
    #tab-k { top:330px; }
    #tab-sub { position:absolute; left:120px; top:385px; font-family:"Oswald"; font-size:32px; letter-spacing:.14em; color:var(--muted); }
    .stage { position:absolute; left:120px; top:470px; width:760px; height:760px; perspective:1200px; }
    .tbl { position:absolute; inset:0; transform-style:preserve-3d; }
    .row { position:absolute; left:0; width:760px; height:128px; display:flex; align-items:center; gap:26px; padding:0 30px;
           background:linear-gradient(90deg, rgba(255,255,255,.12), rgba(255,255,255,.03)); border:2px solid rgba(255,255,255,.14); border-radius:22px; }
    .row b { font-family:"League Gothic"; font-size:84px; width:50px; color:var(--muted); font-weight:400; }
    .row .nm { font-family:"Inter"; font-weight:900; font-size:44px; flex:1; letter-spacing:-.01em; }
    .row i { font-family:"League Gothic"; font-style:normal; font-size:84px; }
    #tab-r2 { border-color:var(--volt); background:linear-gradient(90deg, rgba(215,255,58,.28), rgba(215,255,58,.05)); }
    #tab-r2 .nm, #tab-r2 b, #tab-r2 i { color:var(--volt); }
    .ghost { opacity:.25; } .ghost .bar { flex:1; height:26px; background:rgba(255,255,255,.4); border-radius:13px; }
''', f'''
      <div class="kicker" id="tab-k">Champions League</div>
      <div id="tab-sub">LEAGUE PHASE · AFTER MATCHDAY 5</div>
      <div class="stage"><div class="tbl" id="tab-tbl">{rh}
      </div></div>
''', f'''
    tl.fromTo("#tab-tbl", {{ rotationX: 22, rotationY: -16, z: -120 }}, {{ rotationX: 10, rotationY: -6, z: 0, duration: {e-s}, ease: "power1.out" }}, 0);
    {js}
    tl.fromTo("#tab-n2", {{ opacity: .4 }}, {{ opacity: 1, duration: .2, yoyo: true, repeat: 5, ease: "none" }}, {T(18)-s:.2f});
    tl.fromTo("#table-cam", {{ scale: 1, transformOrigin: "450px 830px" }}, {{ scale: 1.18, duration: 1.2, ease: "power2.inOut" }}, {T(16)-s:.2f});
'''))

# ---------------------------------------------------------------- S3 this is Como
s, e = 7.95, 9.28
add('como', s, e, scene('como', '''
    #como-title { left:110px; top:520px; font-size:330px; color:var(--ink); letter-spacing:.02em; } .lt { display:inline-block; }
    #como-k { top:430px; }
    #como-sub { position:absolute; left:120px; top:830px; font-family:"Oswald"; font-weight:700; font-size:44px; letter-spacing:.3em; color:var(--volt); }
''', '''
      <img class="photo" id="como-photo" src="assets/img/night.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="como-k">This is</div>
      <div class="huge" id="como-title"><span class="lt" id="como-l0">C</span><span class="lt" id="como-l1">o</span><span class="lt" id="como-l2">m</span><span class="lt" id="como-l3">o</span></div>
      <div id="como-sub">COMO 1907 · ITALY</div>
''', f'''
    tl.fromTo("#como-photo", {{ scale: 1.1, x: 0 }}, {{ scale: 1.22, x: -60, duration: {e-s}, ease: "none" }}, 0);
    [0,1,2,3].forEach((i) => tl.fromTo("#como-l" + i, {{ x: (i - 1.5) * 70, opacity: .2 }}, {{ x: 0, opacity: 1, duration: .5, ease: "power3.out" }}, {T(22)-s-0.25:.2f}));
    tl.fromTo("#como-sub", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, {T(22)-s:.2f});
'''))

# ---------------------------------------------------------------- pyramid (used twice)
def pyramid(cid, s, e, mode):
    tiers = [('Serie A', 1), ('Serie B', 2), ('Serie C', 3), ('Serie D', 4)]
    slabs = ''.join(f'''
        <div class="slab" id="{cid}-t{i}" style="top:{60 + i*130}px; left:{(3-i)*60}px; width:{420 + i*120}px"><span>{n}</span><em>TIER {lvl}</em></div>''' for i, (n, lvl) in enumerate(tiers))
    css = f'''
    .stage {{ position:absolute; left:120px; top:470px; width:760px; height:620px; perspective:1100px; }}
    .pyr {{ position:absolute; inset:0; transform-style:preserve-3d; }}
    .slab {{ position:absolute; height:120px; display:flex; align-items:center; justify-content:space-between; padding:0 30px;
            background:linear-gradient(180deg, rgba(60,123,255,.55), rgba(60,123,255,.18)); border:2px solid rgba(160,190,255,.5); border-radius:16px;
            box-shadow:0 30px 0 -6px rgba(10,20,60,.9), 0 40px 60px rgba(0,0,0,.5); }}
    .slab span {{ font-family:"League Gothic"; font-size:76px; text-transform:uppercase; }}
    .slab em {{ font-style:normal; font-family:"Oswald"; font-weight:700; font-size:26px; letter-spacing:.2em; color:rgba(255,255,255,.7); }}
    #{cid}-k {{ top:330px; }}
'''
    if mode == 'drop':
        css += f'''
    #{cid}-t3 {{ background:linear-gradient(180deg, rgba(255,61,61,.7), rgba(255,61,61,.25)); border-color:#ff8a8a; }}
    #{cid}-year {{ left:120px; top:370px; font-size:120px; color:var(--red); }}
    #{cid}-tag {{ position:absolute; left:330px; top:392px; padding:10px 22px; border:4px solid var(--ink); border-radius:12px; font-family:"Oswald"; font-weight:700; font-size:40px; letter-spacing:.16em; }}
'''
        html = f'''
      <div class="kicker" id="{cid}-k" style="top:300px">Italian football pyramid</div>
      <div class="stage"><div class="pyr" id="{cid}-pyr">{slabs}
      </div></div>
      <div class="huge" id="{cid}-year">2017</div>
      <div id="{cid}-tag">AMATEUR</div>
'''
        js = f'''
    tl.fromTo("#{cid}-pyr", {{ rotationX: 38, rotationZ: -3, y: 0 }}, {{ rotationX: 30, rotationZ: 0, y: -40, duration: {e-s}, ease: "power1.inOut" }}, 0);
    tl.fromTo(".slab", {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: .3, stagger: .08, ease: "power3.out" }}, 0);
    tl.fromTo("#{cid}-year", {{ opacity: 0, scale: 1.4, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: .3, ease: "power4.out" }}, {T(24)-s:.2f});
    tl.fromTo("#{cid}-tag", {{ opacity: 0, rotation: -8, scale: 1.5 }}, {{ opacity: 1, rotation: -4, scale: 1, duration: .25, ease: "back.out(2)" }}, {T(30)-s:.2f});
    tl.fromTo("#{cid}-t3", {{ x: 0 }}, {{ x: 8, duration: .06, yoyo: true, repeat: 5, ease: "none" }}, {T(29)-s:.2f});
'''
    else:
        css += f'''
    .ball {{ position:absolute; width:90px; height:90px; border-radius:50%; background:radial-gradient(circle at 35% 30%, #fff, var(--volt) 55%, #8aa61a); box-shadow:0 0 50px rgba(215,255,58,.8); }}
    .yr {{ position:absolute; font-family:"League Gothic"; font-size:84px; color:var(--volt); }}
'''
        ys = [(T(46), '2019'), (T(47), '2021'), (T(48), '2024')]
        ballpos = [(600 + 3*0, 150 + 3*150 + 15)]
        html = f'''
      <div class="kicker" id="{cid}-k">Promotion × 3</div>
      <div class="stage"><div class="pyr" id="{cid}-pyr">{slabs}
        <div class="ball" id="{cid}-ball" style="left:0; top:0"></div>
        ''' + ''.join(f'<div class="yr" id="{cid}-y{k}" style="left:{600 - k*60 + 100}px; top:{60 + (2-k)*130 + 10}px">{yv}</div>' for k, (_, yv) in enumerate(ys)) + '''
      </div></div>
'''
        # ball sits at the right end of each slab
        pos = [(420 + 3*120 + 3*0 - 40 + 0, 150 + 3*150 + 15)]
        def bp(i): return ((3 - i) * 60 + 420 + i * 120 - 120, 60 + i * 130 + 15)
        js = f'''
    tl.fromTo("#{cid}-pyr", {{ rotationX: 30, y: -40 }}, {{ rotationX: 24, y: 30, duration: {e-s}, ease: "power1.inOut" }}, 0);
    tl.fromTo("#{cid}-ball", {{ x: {bp(3)[0]}, y: {bp(3)[1]} }}, {{ x: {bp(3)[0]}, y: {bp(3)[1]}, duration: .01 }}, 0);
'''
        for k, (t, _) in enumerate(ys):
            frm, to = bp(3 - k), bp(2 - k)
            js += f'''
    tl.fromTo("#{cid}-ball", {{ x: {frm[0]}, y: {frm[1]} }}, {{ keyframes: [{{ x: {(frm[0]+to[0])/2}, y: {to[1]-120}, duration: .18, ease: "power2.out" }}, {{ x: {to[0]}, y: {to[1]}, duration: .16, ease: "power2.in" }}], immediateRender: false }}, {t-s-0.1:.2f});
    tl.fromTo("#{cid}-t{2-k}", {{ boxShadow: "0 30px 0 -6px rgba(10,20,60,.9), 0 0 0 rgba(215,255,58,0)" }}, {{ boxShadow: "0 30px 0 -6px rgba(10,20,60,.9), 0 0 80px rgba(215,255,58,.9)", duration: .2, yoyo: true, repeat: 1, ease: "none", immediateRender: false }}, {t-s+0.2:.2f});
    tl.fromTo("#{cid}-y{k}", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: .2, ease: "power3.out" }}, {t-s+0.1:.2f});'''
    add(cid, s, e, scene(cid, css, html, js))

pyramid('serd', 9.28, 14.2, 'drop')

# ---------------------------------------------------------------- S5 takeover
s, e = 14.2, 19.45
dots = ''.join(f'<i style="left:{x*44}px; top:{y*44}px"></i>' for y in range(18) for x in range(18) if (x * 7 + y * 13) % 5)
add('deal', s, e, scene('deal', '''
    .grid { position:absolute; left:110px; top:330px; width:800px; height:800px; perspective:1000px; }
    .gin { position:absolute; inset:0; transform-style:preserve-3d; }
    .gin i { position:absolute; width:6px; height:6px; border-radius:50%; background:rgba(160,190,255,.35); }
    .pin { position:absolute; width:34px; height:34px; border-radius:50%; background:var(--volt); box-shadow:0 0 40px var(--volt); }
    .pl { position:absolute; font-family:"Oswald"; font-weight:700; font-size:40px; letter-spacing:.16em; }
    #deal-card { left:120px; top:760px; width:700px; height:230px; padding:30px 36px; }
    #deal-card .y { font-family:"League Gothic"; font-size:96px; color:var(--volt); line-height:.9; }
    #deal-card .t { font-family:"Inter"; font-weight:900; font-size:40px; margin-top:12px; }
    #deal-card .s { font-family:"Inter"; font-weight:700; font-size:28px; color:var(--muted); margin-top:6px; }
    #deal-next { left:120px; top:420px; font-size:150px; color:var(--volt); }
''', f'''
      <div class="grid"><div class="gin" id="deal-gin">{dots}
        <svg width="800" height="800" style="position:absolute;left:0;top:0;overflow:visible"><path id="deal-arc" d="M 600 600 Q 400 -60 140 170" fill="none" stroke="#D7FF3A" stroke-width="8" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/></svg>
        <div class="pin" style="left:583px; top:583px"></div><div class="pl" style="left:440px; top:630px">INDONESIA</div>
        <div class="pin" id="deal-como" style="left:123px; top:153px"></div><div class="pl" style="left:60px; top:90px">COMO, ITALY</div>
      </div></div>
      <div class="glass" id="deal-card"><div class="y">2019</div><div class="t">The Hartono brothers</div><div class="s">Indonesian billionaires buy the club</div></div>
      <div class="huge" id="deal-next">What<br>happened<br>next…</div>
''', f'''
    tl.fromTo("#deal-gin", {{ rotationX: 40, rotationZ: -10, scale: .9 }}, {{ rotationX: 28, rotationZ: 4, scale: 1, duration: {e-s}, ease: "power1.inOut" }}, 0);
    tl.fromTo("#deal-arc", {{ attr: {{ "stroke-dashoffset": 900 }} }}, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 1.1, ease: "power2.inOut" }}, {T(34)-s-0.2:.2f});
    tl.fromTo("#deal-como", {{ scale: 1 }}, {{ scale: 1.8, duration: .25, yoyo: true, repeat: 1, ease: "power2.out" }}, {T(34)-s+0.9:.2f});
    tl.fromTo("#deal-card", {{ opacity: 0, y: 60, rotationX: -30 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: .45, ease: "power3.out" }}, {T(37)-s-0.3:.2f});
    tl.fromTo(".grid, #deal-card", {{ opacity: 1 }}, {{ opacity: 0, duration: .25, ease: "power2.in", immediateRender: false }}, {T(40)-s-0.2:.2f});
    tl.fromTo("#deal-next", {{ opacity: 0, scale: .8, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: .35, ease: "power3.out" }}, {T(40)-s:.2f});
    tl.fromTo("#deal-cam", {{ scale: 1, rotation: 0 }}, {{ scale: 1.12, rotation: -2, duration: .3, ease: "power4.out" }}, {T(45)-s:.2f});
'''))

pyramid('climb', 19.45, 22.35, 'climb')

# ---------------------------------------------------------------- S7 21 years
s, e = 22.35, 25.95
add('back', s, e, scene('back', '''
    #back-k { top:330px; }
    #back-n { left:120px; top:390px; font-size:430px; color:var(--volt); font-variant-numeric:tabular-nums; }
    #back-y { left:120px; top:760px; font-size:120px; }
    #back-s { position:absolute; left:120px; top:880px; width:660px; font-weight:800; font-size:38px; color:var(--muted); }
''', '''
      <img class="photo" id="back-photo" src="assets/img/stadium.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="back-k">Back in Serie A · 2024</div>
      <div class="huge" id="back-n">0</div>
      <div class="huge" id="back-y">Years waiting</div>
      <div id="back-s">Last top-flight season before: 2002-03</div>
''', f'''
    tl.fromTo("#back-photo", {{ scale: 1.1, y: 0 }}, {{ scale: 1.2, y: -60, duration: {e-s}, ease: "none" }}, 0);
    const nEl = document.querySelector("#back-n"); const st = {{ v: 0 }};
    tl.fromTo(st, {{ v: 0 }}, {{ v: 21, duration: 1.4, ease: "power2.out", onUpdate: () => {{ nEl.textContent = String(Math.round(st.v)); }} }}, {T(58)-s-1.2:.2f});
    tl.fromTo("#back-n", {{ scale: 1.15, transformOrigin: "0% 50%" }}, {{ scale: 1, duration: .3, ease: "power4.out", immediateRender: false }}, {T(58)-s+0.2:.2f});
    tl.fromTo("#back-s", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {T(55)-s:.2f});
'''))

# ---------------------------------------------------------------- S8 the names
s, e = 25.95, 30.8
sil = '''<svg viewBox="0 0 200 200" class="sil"><defs><linearGradient id="SG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb0ff"/><stop offset="1" stop-color="#1a2a66"/></linearGradient></defs><circle cx="100" cy="70" r="38" fill="url(#SG)"/><path d="M28 200 C 32 130, 70 118, 100 118 C 130 118, 168 130, 172 200 Z" fill="url(#SG)"/></svg>'''
add('names', s, e, scene('names', '''
    #names-k { top:330px; }
    .stage { position:absolute; left:120px; top:400px; width:780px; height:640px; perspective:1200px; }
    .card { position:absolute; width:340px; height:560px; padding:28px; display:flex; flex-direction:column; justify-content:flex-end; overflow:hidden; }
    .card .sil { position:absolute; left:60px; top:20px; width:220px; height:220px; opacity:.9; }
    .card .role { font-family:"Oswald"; font-weight:700; font-size:28px; letter-spacing:.18em; color:var(--volt); }
    .card .nm { font-family:"League Gothic"; font-size:84px; line-height:.9; text-transform:uppercase; margin-top:8px; }
    .card .x { font-family:"Inter"; font-weight:700; font-size:28px; color:var(--muted); margin-top:10px; }
''', f'''
      <div class="kicker" id="names-k">The names</div>
      <div class="stage">
        <div class="glass card" id="names-c1" style="left:0; top:0">{sil}<div class="role">Head coach</div><div class="nm">Cesc<br>Fàbregas</div><div class="x">Ex-Arsenal & Barça</div></div>
        <div class="glass card" id="names-c2" style="left:380px; top:60px">{sil.replace('SG','SG2')}<div class="role">Shareholder</div><div class="nm">Thierry<br>Henry</div><div class="x">Invested 2022</div></div>
      </div>
''', f'''
    tl.fromTo("#names-c1", {{ opacity: 0, rotationY: -70, x: -80 }}, {{ opacity: 1, rotationY: 8, x: 0, duration: .55, ease: "power3.out" }}, {T(62)-s-0.3:.2f});
    tl.fromTo("#names-c2", {{ opacity: 0, rotationY: 70, x: 80 }}, {{ opacity: 1, rotationY: -8, x: 0, duration: .55, ease: "power3.out" }}, {T(65)-s-0.3:.2f});
    tl.fromTo("#names-cam", {{ scale: 1.05, transformOrigin: "120px 700px" }}, {{ scale: 1, duration: {e-s}, ease: "none" }}, 0);
'''))

# ---------------------------------------------------------------- S9 Serie A table
s, e = 30.8, 34.45
sa = [('1', 'Inter', 'Champions'), ('2', 'Napoli', ''), ('3', 'Roma', ''), ('4', 'Como', '71 pts')]
rows = ''.join(f'<div class="row" id="sa-r{i}" style="top:{i*130}px"><b>{p}</b><span>{n}</span><i>{x}</i></div>' for i, (p, n, x) in enumerate(sa))
add('seriea', s, e, scene('seriea', '''
    #sa-k { top:330px; }
    #sa-sub { position:absolute; left:120px; top:385px; font-family:"Oswald"; font-size:32px; letter-spacing:.14em; color:var(--muted); }
    .stage { position:absolute; left:120px; top:470px; width:760px; height:600px; perspective:1200px; }
    .tbl { position:absolute; inset:0; transform-style:preserve-3d; }
    .row { position:absolute; width:760px; height:112px; display:flex; align-items:center; gap:24px; padding:0 30px; border-radius:20px;
           background:rgba(255,255,255,.07); border:2px solid rgba(255,255,255,.12); }
    .row b { font-family:"League Gothic"; font-weight:400; font-size:72px; width:44px; color:var(--muted); }
    .row span { flex:1; font-weight:900; font-size:44px; }
    .row i { font-style:normal; font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.1em; color:var(--muted); text-transform:uppercase; }
    #sa-r3 { background:linear-gradient(90deg, rgba(215,255,58,.3), rgba(215,255,58,.06)); border-color:var(--volt); }
    #sa-r3 b, #sa-r3 span, #sa-r3 i { color:var(--volt); }
    #sa-ucl { position:absolute; left:120px; top:1000px; padding:14px 26px; border-radius:14px; background:var(--volt); color:#0b1200; font-family:"Oswald"; font-weight:700; font-size:34px; letter-spacing:.12em; }
''', f'''
      <div class="kicker" id="sa-k">Serie A 2025-26</div>
      <div id="sa-sub">FINAL TABLE · TOP FOUR</div>
      <div class="stage"><div class="tbl" id="sa-tbl">{rows}</div></div>
      <div id="sa-ucl">FIRST EVER EUROPEAN QUALIFICATION</div>
''', f'''
    tl.fromTo("#sa-tbl", {{ rotationX: 18, rotationY: 14 }}, {{ rotationX: 8, rotationY: 4, duration: {e-s}, ease: "power1.out" }}, 0);
    tl.fromTo("#sa-tbl .row", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: .3, stagger: .1, ease: "power3.out" }}, 0);
    tl.fromTo("#sa-r3", {{ scale: 1 }}, {{ scale: 1.06, duration: .25, ease: "back.out(3)", immediateRender: false }}, {T(72)-s:.2f});
    tl.fromTo("#sa-ucl", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, {T(74)-s:.2f});
'''))

# ---------------------------------------------------------------- S10 results
s, e = 34.45, 38.5
def score_card(i, md, opp, top, t):
    return f'<div class="glass sc" id="res-c{i}" style="top:{top}px"><div class="md">{md}</div><div class="ln"><span>Como</span><b>4–1</b><span class="op">{opp}</span></div></div>'
add('results', s, e, scene('results', '''
    #res-k { top:330px; }
    .stage { position:absolute; left:120px; top:420px; width:760px; height:640px; perspective:1100px; }
    .sc { left:0; width:700px; height:250px; padding:26px 34px; }
    .sc .md { font-family:"Oswald"; font-weight:700; font-size:28px; letter-spacing:.18em; color:var(--muted); }
    .sc .ln { display:flex; align-items:center; justify-content:space-between; margin-top:20px; }
    .sc span { font-family:"League Gothic"; font-size:84px; text-transform:uppercase; width:230px; }
    .sc .op { text-align:right; color:rgba(255,255,255,.8); font-size:64px; }
    .sc b { font-family:"League Gothic"; font-weight:400; font-size:130px; color:var(--volt); }
''', f'''
      <div class="kicker" id="res-k">Champions League debut</div>
      <div class="stage">
        {score_card(1, 'MATCHDAY 1 · 10 SEP', 'RB Leipzig', 0, T(79))}
        {score_card(2, 'MATCHDAY 3 · 21 OCT', 'Man United', 300, T(83))}
      </div>
''', f'''
    tl.fromTo("#res-c1", {{ opacity: 0, rotationX: 80, y: -40 }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .45, ease: "power3.out" }}, {T(79)-s-0.25:.2f});
    tl.fromTo("#res-c2", {{ opacity: 0, rotationX: 80, y: -40 }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .45, ease: "power3.out" }}, {T(83)-s-0.25:.2f});
    tl.fromTo("#results-cam", {{ scale: 1, transformOrigin: "120px 560px" }}, {{ scale: 1.06, duration: {e-s}, ease: "none" }}, 0);
'''))

# ---------------------------------------------------------------- S11 Lens
s, e = 38.5, 45.95
add('lens', s, e, scene('lens', '''
    #root { background:#020308; }
    #lens-came { left:120px; top:420px; font-size:120px; color:var(--muted); }
    #lens-name { left:120px; top:520px; font-size:200px; }
    #lens-nine { left:110px; top:360px; font-size:560px; color:var(--volt); text-shadow:0 0 80px rgba(215,255,58,.6); }
    #lens-one { left:590px; top:360px; font-size:560px; color:rgba(255,255,255,.85); }
    #lens-dash { left:395px; top:360px; font-size:560px; color:rgba(255,255,255,.5); }
    #lens-away { position:absolute; left:120px; top:880px; padding:10px 24px; border:4px solid var(--volt); border-radius:12px; color:var(--volt); font-family:"Oswald"; font-weight:700; font-size:40px; letter-spacing:.16em; }
    #lens-rec { left:120px; top:330px; width:760px; height:500px; padding:40px; }
    #lens-rec .a { font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.2em; color:var(--volt); }
    #lens-rec .b { font-family:"League Gothic"; font-size:118px; line-height:.92; text-transform:uppercase; margin-top:18px; }
    #lens-rec .c { font-family:"Inter"; font-weight:700; font-size:30px; color:var(--muted); margin-top:22px; }
    .ray { position:absolute; left:450px; top:600px; width:2400px; height:60px; margin:-30px 0 0 -1200px; background:linear-gradient(90deg, transparent, rgba(215,255,58,.25), transparent); }
''', f'''
      <div class="ray" id="lens-ray1" data-layout-ignore></div><div class="ray" id="lens-ray2" data-layout-ignore></div>
      <div class="huge" id="lens-came">Then came</div>
      <div class="huge" id="lens-name">Lens</div>
      <div class="huge" id="lens-nine">9</div>
      <div class="huge" id="lens-dash">–</div>
      <div class="huge" id="lens-one">1</div>
      <div id="lens-away">AWAY FROM HOME</div>
      <div class="glass" id="lens-rec"><div class="a">LENS 1–9 COMO · 4 NOV 2026</div><div class="b">Biggest away win in Champions League history</div><div class="c">First away side ever to score nine</div></div>
''', f'''
    tl.fromTo("#lens-came", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {T(87)-s-0.1:.2f});
    tl.fromTo("#lens-name", {{ opacity: 0, scale: 1.3, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: .35, ease: "power4.out" }}, {T(89)-s-0.05:.2f});
    tl.fromTo("#lens-came, #lens-name", {{ opacity: 1 }}, {{ opacity: 0, duration: .15, immediateRender: false }}, {T(90)-s-0.15:.2f});
    tl.fromTo("#lens-nine", {{ opacity: 0, scale: 2.2, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: .22, ease: "power4.in" }}, {T(90)-s-0.1:.2f});
    tl.fromTo("#lens-dash", {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {T(91)-s-0.2:.2f});
    tl.fromTo("#lens-one", {{ opacity: 0, scale: 2.2, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: .22, ease: "power4.in" }}, {T(91)-s-0.1:.2f});
    tl.fromTo("#lens-cam", {{ x: 0, y: 0 }}, {{ x: 14, y: -10, duration: .05, yoyo: true, repeat: 5, ease: "none" }}, {T(90)-s+0.12:.2f});
    tl.fromTo("#lens-cam", {{ x: 0, y: 0 }}, {{ x: -14, y: 10, duration: .05, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, {T(91)-s+0.12:.2f});
    tl.fromTo("#lens-ray1", {{ rotation: 20, opacity: 0 }}, {{ rotation: 60, opacity: 1, duration: 3, ease: "none" }}, {T(90)-s:.2f});
    tl.fromTo("#lens-ray2", {{ rotation: -30, opacity: 0 }}, {{ rotation: -70, opacity: 1, duration: 3, ease: "none" }}, {T(90)-s:.2f});
    tl.fromTo("#lens-away", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, {T(92)-s:.2f});
    tl.fromTo("#lens-nine, #lens-dash, #lens-one, #lens-away", {{ opacity: 1 }}, {{ opacity: 0, duration: .2, immediateRender: false }}, {T(95)-s-0.2:.2f});
    tl.fromTo("#lens-rec", {{ opacity: 0, rotationX: 60, y: 80 }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .5, ease: "power3.out" }}, {T(95)-s:.2f});
'''))

# ---------------------------------------------------------------- S12 points + quote
s, e = 45.95, 51.55
res = [('W', 'RBL'), ('L', 'FEY'), ('W', 'MUN'), ('W', 'LENS'), ('W', 'AEK')]
badges = ''.join(f'<div class="bd {"l" if r=="L" else ""}" id="pts-b{i}" style="left:{i*152}px"><b>{r}</b><span>{x}</span></div>' for i, (r, x) in enumerate(res))
add('points', s, e, scene('points', '''
    #pts-k { top:330px; }
    .row5 { position:absolute; left:120px; top:400px; width:760px; height:170px; }
    .bd { position:absolute; top:0; width:136px; height:160px; border-radius:20px; background:rgba(215,255,58,.16); border:2px solid var(--volt); display:flex; flex-direction:column; align-items:center; justify-content:center; }
    .bd b { font-family:"League Gothic"; font-weight:400; font-size:80px; color:var(--volt); line-height:1; }
    .bd span { font-family:"Oswald"; font-weight:700; font-size:28px; letter-spacing:.06em; color:var(--muted); }
    .bd.l { background:rgba(255,61,61,.14); border-color:var(--red); } .bd.l b { color:var(--red); }
    #pts-n { left:120px; top:600px; font-size:300px; color:var(--ink); font-variant-numeric:tabular-nums; }
    #pts-u { left:420px; top:700px; font-size:110px; color:var(--volt); }
    #pts-q { left:120px; top:420px; width:760px; height:420px; padding:40px; }
    #pts-q .m { font-family:"League Gothic"; font-size:200px; line-height:.5; color:var(--volt); }
    #pts-q .t { font-family:"League Gothic"; font-size:150px; line-height:.9; text-transform:uppercase; margin-top:20px; }
    #pts-q .a { font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.18em; color:var(--muted); margin-top:20px; }
''', f'''
      <div class="kicker" id="pts-k">Five games · Champions League</div>
      <div class="row5" id="pts-row">{badges}</div>
      <div class="huge" id="pts-n">0</div>
      <div class="huge" id="pts-u">Points</div>
      <div class="glass" id="pts-q"><div class="m">“</div><div class="t">It's not normal.</div><div class="a">CESC FÀBREGAS · HEAD COACH</div></div>
''', f'''
    tl.fromTo("#pts-row .bd", {{ opacity: 0, y: 40, rotationX: 70 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: .3, stagger: .14, ease: "back.out(2)" }}, 0.05);
    const pn = document.querySelector("#pts-n"); const pv = {{ v: 0 }};
    tl.fromTo(pv, {{ v: 0 }}, {{ v: 12, duration: 1.3, ease: "power2.out", onUpdate: () => {{ pn.textContent = String(Math.round(pv.v)); }} }}, {T(103)-s-0.1:.2f});
    tl.fromTo("#pts-row, #pts-n, #pts-u, #pts-k", {{ opacity: 1 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, {T(108)-s-0.25:.2f});
    tl.fromTo("#pts-q", {{ opacity: 0, scale: .85, rotationY: -25 }}, {{ opacity: 1, scale: 1, rotationY: 0, duration: .45, ease: "power3.out" }}, {T(108)-s:.2f});
    tl.fromTo("#pts-q .t", {{ color: "#ffffff" }}, {{ color: "#D7FF3A", duration: .3, ease: "none" }}, {T(112)-s:.2f});
'''))

# ---------------------------------------------------------------- S13 CTA
s, e = 51.55, DUR
add('cta', s, e, scene('cta', '''
    #cta-k { top:330px; }
    .fx { position:absolute; left:120px; width:760px; height:130px; display:flex; align-items:center; gap:24px; padding:0 30px; }
    .fx b { font-family:"Oswald"; font-weight:700; font-size:28px; letter-spacing:.18em; color:var(--muted); }
    .fx span { font-family:"League Gothic"; font-size:88px; text-transform:uppercase; }
    .opt { position:absolute; top:420px; width:350px; height:420px; border-radius:28px; display:flex; flex-direction:column; align-items:center; justify-content:center; }
    .opt span { font-family:"League Gothic"; font-size:104px; text-transform:uppercase; }
    .opt em { font-style:normal; font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.2em; margin-top:14px; }
    #cta-a { left:120px; background:linear-gradient(160deg, rgba(60,123,255,.6), rgba(60,123,255,.15)); border:3px solid var(--blue); }
    #cta-b { left:530px; background:linear-gradient(160deg, rgba(215,255,58,.45), rgba(215,255,58,.1)); border:3px solid var(--volt); }
    #cta-or { position:absolute; left:455px; top:580px; width:100px; height:100px; border-radius:50%; background:#060A17; border:3px solid #fff; display:flex; align-items:center; justify-content:center; font-family:"League Gothic"; font-size:56px; }
    #cta-c { left:120px; top:880px; font-size:110px; color:var(--volt); }
    #cta-arrow { position:absolute; left:560px; top:880px; font-family:"League Gothic"; font-size:110px; color:var(--volt); }
    #cta-brand { position:absolute; left:120px; top:1010px; font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.5em; color:rgba(255,255,255,.75); }
''', '''
      <div class="kicker" id="cta-k">Still to come</div>
      <div class="glass fx" id="cta-f1" style="top:420px"><b>VS</b><span>Paris Saint-Germain</span></div>
      <div class="glass fx" id="cta-f2" style="top:580px"><b>VS</b><span>Barcelona</span></div>
      <div class="opt" id="cta-a"><span>Fairytale</span><em>A</em></div>
      <div class="opt" id="cta-b"><span>Superclub</span><em>B</em></div>
      <div id="cta-or">OR</div>
      <div class="huge" id="cta-c">Comment</div>
      <div id="cta-arrow">↓</div>
      <div id="cta-brand">TOUCHLINE</div>
''', f'''
    tl.fromTo("#cta-f1", {{ opacity: 0, x: 100, rotationY: -40 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .4, ease: "power3.out" }}, {T(115)-s-0.2:.2f});
    tl.fromTo("#cta-f2", {{ opacity: 0, x: 100, rotationY: -40 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .4, ease: "power3.out" }}, {T(117)-s-0.2:.2f});
    tl.fromTo("#cta-f1, #cta-f2, #cta-k", {{ opacity: 1 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, {T(122)-s-0.25:.2f});
    tl.fromTo("#cta-a", {{ opacity: 0, x: -120, rotationY: 50 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .45, ease: "power3.out" }}, {T(126)-s-0.3:.2f});
    tl.fromTo("#cta-or", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(3)" }}, {T(127)-s-0.1:.2f});
    tl.fromTo("#cta-b", {{ opacity: 0, x: 120, rotationY: -50 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .45, ease: "power3.out" }}, {T(130)-s-0.3:.2f});
    tl.fromTo("#cta-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: .35, ease: "power3.out" }}, {T(131)-s-0.1:.2f});
    tl.fromTo("#cta-arrow", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 20, duration: .4, yoyo: true, repeat: 4, ease: "sine.inOut" }}, {T(131)-s:.2f});
    tl.fromTo("#cta-brand", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, {T(131)-s:.2f});
'''))

# ---------------------------------------------------------------- captions
KEY = re.compile(r"^(nine|bankrupt|real|madrid|psg|como|2017|serie|d|amateur|indonesian|billionaire|ridiculous|promotion|twenty-one|fàbregas|cesc|thierry|henry|shareholder|fourth|four-one|leipzig|manchester|united|lens|nine\.\.\.|one|biggest|twelve|normal|barcelona|fairytale|superclub|comments|champions|league|history)$", re.I)
groups, cur = [], []
for i, w in enumerate(W):
    cur.append(i)
    if re.search(r'[.?!,:"]$|\.\.\.$', w['w']) or len(cur) == 3:
        groups.append(cur); cur = []
if cur: groups.append(cur)
cap_html, cap_js = [], []
for g, idx in enumerate(groups):
    gs = W[idx[0]]['s'] + VO - 0.05
    ge = (W[groups[g+1][0]]['s'] + VO - 0.05) if g + 1 < len(groups) else DUR
    ge = min(ge, W[idx[-1]]['e'] + VO + 0.6) if g + 1 < len(groups) else ge
    spans = ' '.join(f'<span class="w{" k" if KEY.match(re.sub(r"[^\w.\-à-ü]", "", W[i]["w"]).strip(".") or "x") else ""}" id="cw{i}">{W[i]["w"].upper()}</span>' for i in idx)
    cap_html.append(f'      <div class="cg clip" id="cg{g}" data-start="{gs:.2f}" data-duration="{ge-gs:.2f}" data-track-index="0" data-layout-allow-occlusion data-layout-allow-overlap><div class="in" id="cgi{g}">{spans}</div></div>')
    cap_js.append(f'    tl.fromTo("#cgi{g}", {{ y: 26, opacity: 0, scale: .92 }}, {{ y: 0, opacity: 1, scale: 1, duration: .14, ease: "back.out(2)" }}, {gs:.2f});')
    for i in idx:
        t = W[i]['s'] + VO
        cap_js.append(f'    tl.fromTo("#cw{i}", {{ color: "#ffffff", scale: 1 }}, {{ color: "#D7FF3A", scale: 1.1, duration: .08, ease: "none", immediateRender: false }}, {t:.2f});')
        cap_js.append(f'    tl.fromTo("#cw{i}", {{ scale: 1.1 }}, {{ scale: 1, duration: .12, ease: "none", immediateRender: false }}, {max(W[i]["e"], W[i]["s"] + 0.1) + VO:.2f});')
        if 'k' not in spans.split(f'id="cw{i}"')[0].rsplit('<span', 1)[1]:
            cap_js.append(f'    tl.fromTo("#cw{i}", {{ color: "#D7FF3A" }}, {{ color: "#ffffff", duration: .1, ease: "none", immediateRender: false }}, {max(W[i]["e"], W[i]["s"] + 0.1) + VO:.2f});')
open('compositions/caps.html', 'w').write(f'''<template>
  <style>
    #root {{ position:absolute; inset:0; }}
    .cg {{ position:absolute; left:120px; top:1080px; width:640px; height:170px; display:flex; align-items:center; justify-content:center; }}
    .in {{ text-align:center; font-family:"Inter"; font-weight:900; font-size:62px; line-height:1.08; letter-spacing:-.01em; color:#fff;
           text-shadow:0 4px 0 rgba(0,0,0,.55), 0 0 24px rgba(0,0,0,.6); }}
    .w {{ display:inline-block; color:#fff; margin:0 .1em; }}
    .w.k {{ color:#D7FF3A; }}
  </style>
  <div id="root" data-composition-id="caps" data-width="1080" data-height="1920">
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
    window.__timelines["caps"] = tl;
  </script>
</template>
''')

# ---------------------------------------------------------------- SFX + index
sfx = []
cuts = [c[1] for c in SC[1:]]
for k, c in enumerate(cuts):
    if abs(c - 38.5) < 0.01: continue
    sfx.append((f'w{k}', 'whoosh.mp3' if k % 2 else 'whoosh-short.mp3', c - 0.28, 0.57, 0.35))
sfx += [('st', 'impact-bass-2.mp3', T(6) - 0.02, 1.8, 0.7), ('y17', 'impact-bass-1.mp3', T(24), 1.6, 0.45),
        ('r0', 'pop.mp3', T(9) - 0.1, 0.5, 0.4), ('r1', 'pop.mp3', T(12) - 0.1, 0.5, 0.4), ('r2', 'pop.mp3', T(14) - 0.1, 0.5, 0.45),
        ('p0', 'click.mp3', T(46), 0.3, 0.6), ('p1', 'click.mp3', T(47), 0.3, 0.6), ('p2', 'click.mp3', T(48), 0.3, 0.6),
        ('n21', 'impact-bass-1.mp3', T(58) + 0.2, 1.6, 0.45), ('c1', 'whoosh-cinematic.mp3', T(62) - 0.4, 1.2, 0.35),
        ('c2', 'whoosh-cinematic.mp3', T(65) - 0.4, 1.2, 0.35), ('rec', 'impact-bass-2.mp3', T(95), 1.8, 0.5),
        ('q', 'sparkle.mp3', T(108), 1.0, 0.35), ('or', 'pop.mp3', T(127) - 0.1, 0.5, 0.4)]
sfx.sort(key=lambda x: x[2])
lanes_end, audio = [], []
for name, f, st, d, v in sfx:
    lane = next((i for i, le in enumerate(lanes_end) if le <= st), None)
    if lane is None: lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = st + d
    audio.append(f'      <audio id="sfx-{name}" class="clip" src="assets/audio/{f}" data-start="{st:.2f}" data-duration="{d}" data-track-index="{10+lane}" data-volume="{v}"></audio>')

hosts = '\n'.join(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>' for cid, a, b in SC)
open('index.html', 'w').write(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/js/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#060A17; }}
      #root {{ width:100%; height:100%; position:relative; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="bg" data-composition-id="bg" data-composition-src="compositions/bg.html" data-start="0" data-duration="{DUR}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>
{hosts}
      <div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" data-duration="{DUR}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:5"></div>
      <audio id="vo" class="clip" src="assets/audio/vo.mp3" data-start="{VO}" data-duration="58.93" data-track-index="8" data-volume="1"></audio>
      <audio id="music" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="{DUR}" data-track-index="9" data-volume="1"></audio>
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
''')
print('scenes', [(c, a, b) for c, a, b in SC]); print('caption groups', len(groups))
