# Scene definitions for the Haaland rumour-check video (exec'd by build.py after _head.py).
EXTRA = '''
    .tag { position:absolute; padding:8px 18px; border-radius:10px; font-family:"Oswald"; font-weight:700; font-size:32px; letter-spacing:.14em; }
    .unc { background:#FFB020; color:#1a1000; }
    .stamp { position:absolute; font-family:"League Gothic"; text-transform:uppercase; color:var(--red); border:12px solid var(--red); border-radius:16px; padding:6px 30px 0; line-height:.9; }
'''
BASE += EXTRA

# ---------------------------------------------------------------- S1 hook: ElevenLabs tunnel animation
s, e = 0.0, 3.3
add('hook', s, e, scene('hook', '''
    #hook-vid { position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }
    .vshade { position:absolute; inset:0; background:linear-gradient(180deg, rgba(6,10,23,.75) 0%, rgba(6,10,23,.15) 30%, rgba(6,10,23,.1) 50%, rgba(6,10,23,.8) 68%, #060A17 85%); }
    #hook-badge { left:120px; top:310px; }
    #hook-h { left:120px; top:380px; font-size:170px; }
    #hook-h .sky { color:#8CC8FF; }
''', '''
      <video id="hook-vid" class="clip" src="assets/video/tunnel.mp4" data-start="0" data-duration="3.3" muted playsinline></video>
      <div class="vshade"></div>
      <div class="tag unc" id="hook-badge">RUMOUR CHECK</div>
      <div class="huge" id="hook-h">Is Haaland<br><span class="sky">leaving City?</span></div>
''', f'''
    tl.fromTo("#hook-h", {{ y: 0, scale: 1, transformOrigin: "0% 0%" }}, {{ y: -10, scale: 1.03, duration: 3.3, ease: "none" }}, 0);
    tl.fromTo("#hook-badge", {{ opacity: 1 }}, {{ opacity: .5, duration: .25, yoyo: true, repeat: 5, ease: "none" }}, 0.4);
'''))

# ---------------------------------------------------------------- S2 verdict: gavel
s, e = 3.3, 13.6
add('verdict', s, e, scene('verdict', '''
    #vd-photo { left:0; width:1080px; }
    #vd-k { top:330px; }
    #vd-sub { position:absolute; left:120px; top:385px; width:700px; font-family:"Oswald"; font-size:34px; letter-spacing:.1em; color:var(--muted); }
    #vd-stamp { left:120px; top:480px; font-size:220px; }
    #vd-app { left:120px; top:760px; width:700px; height:120px; padding:0 30px; display:flex; align-items:center; justify-content:space-between; }
    #vd-app b { font-family:"League Gothic"; font-weight:400; font-size:76px; text-transform:uppercase; }
    #vd-app i { font-style:normal; font-family:"Oswald"; font-weight:700; font-size:30px; color:var(--volt); letter-spacing:.12em; }
    #vd-pun { left:120px; top:900px; width:700px; height:120px; padding:0 30px; display:flex; align-items:center; justify-content:space-between; border-color:var(--red); }
    #vd-pun b { font-family:"League Gothic"; font-weight:400; font-size:76px; text-transform:uppercase; }
    #vd-q { font-family:"League Gothic"; font-size:96px; color:var(--red); }
''', '''
      <img class="photo" id="vd-photo" src="assets/img/gavel.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="vd-k">September 2026</div>
      <div id="vd-sub">INDEPENDENT COMMISSION</div>
      <div class="stamp" id="vd-stamp">Guilty</div>
      <div class="glass" id="vd-app"><b>Appeal</b><i>LODGED · HEARING BY JAN</i></div>
      <div class="glass" id="vd-pun"><b>Punishment</b><span id="vd-q">???</span></div>
''', f'''
    tl.fromTo("#vd-photo", {{ scale: 1.05, y: 0 }}, {{ scale: 1.2, y: -80, duration: {e-s}, ease: "none" }}, 0);
    tl.fromTo("#vd-sub", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {T(13)-s:.2f});
    tl.fromTo("#vd-stamp", {{ opacity: 0, scale: 1.8, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -6, duration: .22, ease: "power4.in" }}, {T(17)-s-0.15:.2f});
    tl.fromTo("#verdict-cam", {{ x: 0, y: 0 }}, {{ x: 12, y: -8, duration: .05, yoyo: true, repeat: 5, ease: "none" }}, {T(17)-s+0.08:.2f});
    tl.fromTo("#vd-app", {{ opacity: 0, x: 120, rotationY: -40 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .4, ease: "power3.out" }}, {T(26)-s-0.2:.2f});
    tl.fromTo("#vd-pun", {{ opacity: 0, x: 120, rotationY: -40 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .4, ease: "power3.out" }}, {T(28)-s-0.2:.2f});
    tl.fromTo("#vd-q", {{ opacity: 1 }}, {{ opacity: .2, duration: .15, yoyo: true, repeat: 9, ease: "none" }}, {T(29)-s:.2f});
'''))

# ---------------------------------------------------------------- S3 reports: 3D newspaper stack
s, e = 13.6, 22.2
def paper(i, src, head, top, left, rot):
    lines = ''.join(f'<i style="width:{w}%"></i>' for w in (96, 88, 92, 70))
    return f'<div class="paper" data-layout-allow-overlap data-layout-allow-occlusion id="rp-p{i}" style="top:{top}px; left:{left}px"><div class="mast">{src}</div><div class="hd">{head}</div>{lines}</div>'
add('reports', s, e, scene('reports', '''
    #rp-k { top:330px; }
    .stage { position:absolute; left:120px; top:400px; width:760px; height:640px; perspective:1100px; }
    .pile { position:absolute; inset:0; transform-style:preserve-3d; }
    .paper { position:absolute; width:620px; height:420px; padding:26px 30px; background:#f3efe6; color:#141414; border-radius:6px; box-shadow:0 30px 60px rgba(0,0,0,.55); }
    .paper .mast { font-family:"Playfair Display"; font-weight:700; font-size:40px; border-bottom:3px solid #141414; padding-bottom:8px; }
    .paper .hd { font-family:"League Gothic"; font-size:72px; line-height:.95; text-transform:uppercase; margin:14px 0 16px; }
    .paper i { display:block; height:12px; background:#c9c3b6; border-radius:6px; margin:10px 0; }
    #rp-unc { left:120px; top:950px; }
    #rp-when { position:absolute; left:120px; top:1020px; font-family:"Oswald"; font-weight:700; font-size:34px; letter-spacing:.12em; color:var(--volt); }
''', f'''
      <div class="kicker" id="rp-k">Then the reports started</div>
      <div class="stage"><div class="pile" id="rp-pile">
        {paper(0, 'Transfer gossip', 'Haaland exit talk', 40, 140, 0)}
        {paper(1, 'Sports press', 'City star weighs future', 20, 70, 0)}
        {paper(2, 'El Nacional · Spain', 'Haaland considering leaving City', 0, 0, 0)}
      </div></div>
      <div class="tag unc" id="rp-unc">UNCONFIRMED</div>
      <div id="rp-when">TARGET: SUMMER 2027</div>
''', f'''
    tl.fromTo("#rp-pile", {{ rotationX: 30, rotationZ: -8 }}, {{ rotationX: 16, rotationZ: -3, duration: {e-s}, ease: "power1.out" }}, 0);
    tl.fromTo("#rp-p0", {{ opacity: 0, y: -300, rotation: 14 }}, {{ opacity: 1, y: 0, rotation: 6, duration: .35, ease: "power3.out" }}, {T(33)-s-0.3:.2f});
    tl.fromTo("#rp-p1", {{ opacity: 0, y: -300, rotation: -12 }}, {{ opacity: 1, y: 0, rotation: -3, duration: .35, ease: "power3.out" }}, {T(34)-s-0.2:.2f});
    tl.fromTo("#rp-p2", {{ opacity: 0, y: -320, rotation: 10, scale: 1.2 }}, {{ opacity: 1, y: 0, rotation: -1, scale: 1, duration: .4, ease: "power3.out" }}, {T(37)-s-0.25:.2f});
    tl.fromTo("#rp-unc", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: .25, ease: "back.out(2)" }}, {T(39)-s:.2f});
    tl.fromTo("#rp-when", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: .3, ease: "power3.out" }}, {T(47)-s-0.2:.2f});
    tl.fromTo("#reports-cam", {{ scale: 1, transformOrigin: "120px 600px" }}, {{ scale: 1.08, duration: {e-s}, ease: "none" }}, 0);
'''))

# ---------------------------------------------------------------- S4 Barcelona
s, e = 22.2, 24.2
add('barca', s, e, scene('barca', '''
    #bc-photo { object-position:60% 50%; }
    #bc-k { top:330px; }
    #bc-h { left:120px; top:390px; font-size:190px; }
    #bc-tag { left:120px; top:580px; }
''', '''
      <img class="photo" id="bc-photo" src="assets/img/barcelona.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="bc-k">On his list, reportedly</div>
      <div class="huge" id="bc-h">Barcelona</div>
      <div class="tag unc" id="bc-tag">PER EL NACIONAL</div>
''', f'''
    tl.fromTo("#bc-photo", {{ scale: 1.05, x: 40 }}, {{ scale: 1.18, x: -60, duration: {e-s}, ease: "none" }}, 0);
    tl.fromTo("#bc-h", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, 0.1);
'''))

# ---------------------------------------------------------------- S5 father + white stadium
s, e = 24.2, 30.4
flashes = ''.join(f'<div class="fl" id="fa-f{i}" style="left:{x}px; top:{y}px"></div>' for i, (x, y) in enumerate([(160, 520), (700, 460), (420, 700), (860, 760), (260, 860), (620, 600)]))
add('father', s, e, scene('father', '''
    #fa-photo { object-position:50% 50%; opacity:0; }
    .fl { position:absolute; width:420px; height:420px; margin:-210px 0 0 -210px; border-radius:50%; background:radial-gradient(circle, rgba(255,255,255,.95), rgba(255,255,255,0) 60%); opacity:0; }
    #fa-k { top:330px; }
    #fa-card { left:120px; top:400px; width:700px; height:250px; padding:34px; }
    #fa-card .r { font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.18em; color:var(--volt); }
    #fa-card .n { font-family:"League Gothic"; font-size:110px; text-transform:uppercase; line-height:.95; margin-top:10px; }
    #fa-q { left:120px; top:700px; font-size:96px; color:var(--muted); }
    #fa-maybe { left:110px; top:790px; font-size:250px; color:var(--ink); }
''', f'''
      <img class="photo" id="fa-photo" src="assets/img/white-stadium.jpg" alt="">
      <div class="shade"></div>
      <div data-layout-ignore>{flashes}</div>
      <div class="kicker" id="fa-k">His father</div>
      <div class="glass" id="fa-card"><div class="r">ALF-INGE HAALAND</div><div class="n">On Real Madrid</div></div>
      <div class="huge" id="fa-q">His answer:</div>
      <div class="huge" id="fa-maybe">“Maybe.”</div>
''', f'''
    {''.join(f'tl.fromTo("#fa-f{i}", {{ opacity: 0, scale: .4 }}, {{ opacity: .9, scale: 1, duration: .06, yoyo: true, repeat: 1, ease: "none" }}, {0.2 + i * 0.38:.2f});' for i in range(6))}
    tl.fromTo("#fa-card", {{ opacity: 0, rotationX: -50, y: 40 }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .45, ease: "power3.out" }}, {T(56)-s-0.1:.2f});
    tl.fromTo("#fa-photo", {{ opacity: 0, scale: 1.15 }}, {{ opacity: .9, scale: 1.25, duration: 1.2, ease: "power2.out" }}, {T(63)-s-0.4:.2f});
    tl.fromTo("#fa-q", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {T(66)-s:.2f});
    tl.fromTo("#fa-maybe", {{ opacity: 0, scale: 1.6, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: .25, ease: "power4.in" }}, {T(68)-s-0.15:.2f});
    tl.fromTo("#father-cam", {{ x: 0 }}, {{ x: 10, duration: .05, yoyo: true, repeat: 5, ease: "none" }}, {T(68)-s+0.1:.2f});
'''))

# ---------------------------------------------------------------- S6 twist: contract
s, e = 30.4, 40.1
add('twist', s, e, scene('twist', '''
    #tw-photo { object-position:68% 50%; }
    #tw-k { top:330px; }
    #tw-yr { left:120px; top:380px; font-size:360px; color:var(--volt); font-variant-numeric:tabular-nums; }
    #tw-l { left:120px; top:690px; font-size:100px; }
    #tw-q { left:120px; top:400px; width:700px; height:500px; padding:40px; }
    #tw-q .m { font-family:"League Gothic"; font-size:180px; line-height:.5; color:#8CC8FF; }
    #tw-q .t { font-family:"League Gothic"; font-size:104px; line-height:.95; text-transform:uppercase; margin-top:18px; }
    #tw-q .a { font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.18em; color:var(--muted); margin-top:20px; }
''', '''
      <img class="photo" id="tw-photo" src="assets/img/contract.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="tw-k">The twist</div>
      <div class="huge" id="tw-yr">2026</div>
      <div class="huge" id="tw-l">Contract until</div>
      <div class="glass" id="tw-q"><div class="m">“</div><div class="t">I'm a City player, and I'm incredibly happy here.</div><div class="a">ERLING HAALAND</div></div>
''', f'''
    tl.fromTo("#tw-photo", {{ scale: 1.08, x: 0 }}, {{ scale: 1.22, x: -70, duration: {e-s}, ease: "none" }}, 0);
    const yr = document.querySelector("#tw-yr"); const yv = {{ v: 2026 }};
    tl.fromTo(yv, {{ v: 2026 }}, {{ v: 2034, duration: 1.2, ease: "power2.out", onUpdate: () => {{ yr.textContent = String(Math.round(yv.v)); }} }}, {T(77)-s-1.1:.2f});
    tl.fromTo("#tw-yr", {{ scale: 1.15, transformOrigin: "0% 50%" }}, {{ scale: 1, duration: .3, ease: "power4.out", immediateRender: false }}, {T(77)-s+0.1:.2f});
    tl.fromTo("#tw-l", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, {T(74)-s:.2f});
    tl.fromTo("#tw-yr, #tw-l", {{ opacity: 1 }}, {{ opacity: 0, duration: .25, immediateRender: false }}, {T(78)-s-0.25:.2f});
    tl.fromTo("#tw-q", {{ opacity: 0, scale: .85, rotationY: -25 }}, {{ opacity: 1, scale: 1, rotationY: 0, duration: .45, ease: "power3.out" }}, {T(78)-s:.2f});
'''))

# ---------------------------------------------------------------- S7 smoke checklist
s, e = 40.1, 46.2
puffs = ''.join(f'<div class="puff" id="sm-p{i}" style="left:{x}px; top:{y}px; width:{w}px; height:{w}px"></div>' for i, (x, y, w) in enumerate([(-200, 700, 700), (300, 820, 800), (600, 640, 650), (-100, 980, 900), (450, 1050, 750)]))
items = [('Transfer request', T(95), '✕'), ('Bid', T(97), '✕'), ('Smoke', T(99), '✓')]
rows = ''.join(f'<div class="glass ck" id="sm-r{i}" style="top:{400 + i*150}px"><span>{n}</span><b class="{"y" if m == "✓" else "n"}">{m}</b></div>' for i, (n, _, m) in enumerate(items))
add('smoke', s, e, scene('smoke', '''
    .puff { position:absolute; border-radius:50%; background:radial-gradient(circle, rgba(200,215,235,.28), rgba(200,215,235,0) 65%); }
    #sm-k { top:330px; }
    .ck { left:120px; width:700px; height:124px; padding:0 34px; display:flex; align-items:center; justify-content:space-between; }
    .ck span { font-family:"League Gothic"; font-size:84px; text-transform:uppercase; }
    .ck b { font-family:"Inter"; font-weight:900; font-size:70px; }
    .ck b.n { color:var(--red); } .ck b.y { color:var(--volt); }
    #sm-end { left:120px; top:880px; font-size:100px; color:var(--volt); }
''', f'''
      <div data-layout-ignore>{puffs}</div>
      <div class="kicker" id="sm-k">So, what do we actually have?</div>
      {rows}
      <div class="huge" id="sm-end">Where there's smoke…</div>
''', ''.join(f'''
    tl.fromTo("#sm-r{i}", {{ opacity: 0, x: -100 }}, {{ opacity: 1, x: 0, duration: .3, ease: "power3.out" }}, {t - s - 0.15:.2f});''' for i, (_, t, _) in enumerate(items)) + ''.join(f'''
    tl.fromTo("#sm-p{i}", {{ x: 0, y: 0, opacity: .4 }}, {{ x: {(-1)**i * 160}, y: -120, opacity: 1, duration: {e-s}, ease: "sine.inOut" }}, 0);''' for i in range(5)) + f'''
    tl.fromTo("#sm-end", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: .35, ease: "power3.out" }}, {T(100)-s-0.1:.2f});
'''))

# ---------------------------------------------------------------- S8 CTA: three paths
s, e = 46.2, DUR
opts = [('Real Madrid', '#ffffff', 'rgba(255,255,255,.22)', T(111)), ('Barcelona', '#ff4d6d', 'rgba(165,0,68,.45)', T(113)), ('City for life', '#8CC8FF', 'rgba(108,171,221,.4)', T(115))]
cards = ''.join(f'<div class="opt" id="ct-o{i}" style="top:{470 + i*150}px; border-color:{c}; background:linear-gradient(90deg, {bgc}, rgba(255,255,255,.03))"><span style="color:{c}">{n}</span><em>{"ABC"[i]}</em></div>' for i, (n, c, bgc, _) in enumerate(opts))
add('cta', s, e, scene('cta', '''
    #ct-photo { opacity:.35; }
    #ct-k { top:330px; }
    #ct-h { left:120px; top:390px; font-size:80px; }
    .opt { position:absolute; left:120px; width:660px; height:128px; padding:0 34px; display:flex; align-items:center; justify-content:space-between; border:3px solid; border-radius:22px; }
    .opt span { font-family:"League Gothic"; font-size:92px; text-transform:uppercase; }
    .opt em { font-style:normal; font-family:"Oswald"; font-weight:700; font-size:40px; color:var(--muted); }
    #ct-c { left:120px; top:930px; font-size:110px; color:var(--volt); }
    #ct-arrow { position:absolute; left:520px; top:930px; font-family:"League Gothic"; font-size:110px; color:var(--volt); }
    #ct-brand { position:absolute; left:120px; top:1050px; font-family:"Oswald"; font-weight:700; font-size:30px; letter-spacing:.5em; color:rgba(255,255,255,.75); }
''', f'''
      <img class="photo" id="ct-photo" src="assets/img/tunnel.jpg" alt="">
      <div class="shade"></div>
      <div class="kicker" id="ct-k">If City are punished…</div>
      <div class="huge" id="ct-h">Where does he go?</div>
      {cards}
      <div class="huge" id="ct-c">Comment</div>
      <div id="ct-arrow">↓</div>
      <div id="ct-brand">TOUCHLINE</div>
''', f'''
    tl.fromTo("#ct-photo", {{ scale: 1.25, y: 0 }}, {{ scale: 1.1, y: 40, duration: {e-s}, ease: "none" }}, 0);
    tl.fromTo("#ct-h", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .35, ease: "power3.out" }}, {T(104)-s:.2f});
''' + ''.join(f'''
    tl.fromTo("#ct-o{i}", {{ opacity: 0, x: 140, rotationY: -45 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .4, ease: "power3.out" }}, {t - s - 0.2:.2f});''' for i, (_, _, _, t) in enumerate(opts)) + f'''
    tl.fromTo("#ct-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: .35, ease: "power3.out" }}, {T(118)-s-0.1:.2f});
    tl.fromTo("#ct-arrow", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 20, duration: .4, yoyo: true, repeat: 4, ease: "sine.inOut" }}, {T(118)-s:.2f});
    tl.fromTo("#ct-brand", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, {T(118)-s:.2f});
'''))
