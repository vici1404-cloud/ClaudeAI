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
