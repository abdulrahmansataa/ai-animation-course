# Builds index.html + compositions/*.html from tools/vo.json (voice lengths and word times).
# Run from the project folder:  python tools/build.py
import json, os, re

VO = {o["key"]: o for o in json.load(open("tools/vo.json"))}
ORDER = ["hook", "what", "cause", "signs", "spread", "protect", "act"]
LEAD, TAIL, END = 0.25, 0.45, 3.6           # voice starts LEAD into a scene; TAIL of air after it
W, H = 1080, 1920

starts, t = {}, 0.0
for k in ORDER:
    starts[k] = round(t, 3)
    VO[k]["slot"] = round(LEAD + VO[k]["dur"] + TAIL, 3)
    t += VO[k]["slot"]
starts["end"] = round(t, 3)
TOTAL = round(t + END, 3)

def wt(key, word, nth=0):
    """Scene-local start time of a spoken word (case-insensitive, nth match)."""
    hits = [w for w in VO[key]["words"] if re.sub(r"\W", "", w["w"]).lower() == word.lower()]
    return round(LEAD + hits[nth]["s"], 3)

FONT = "'Montserrat', sans-serif"
BASE_CSS = f"""
#root {{ position:absolute; inset:0; font-family:{FONT}; color:var(--ink); overflow:hidden; }}
.kick {{ position:absolute; left:110px; right:110px; top:350px; text-align:center; font:800 34px/1 {FONT};
  letter-spacing:.22em; color:var(--teal); }}
.kick b {{ color:var(--grey); font-weight:800; margin-right:18px; }}
"""

def scene(cid, body, css, js):
    return f"""<template>
  <style>{BASE_CSS}{css}</style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""

def kick(n, label):
    return f'    <div class="kick" id="{k}-kick"><b>{n:02d}</b>{label}</div>'

def kick_in(sel):
    return f'    tl.fromTo("{sel}", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.45, ease:"power3.out"}}, 0.05);'

scenes = {}

# 1 HOOK: the question is on screen at frame 0; symptoms stamp in as they are said.
k = "hook"
scenes[k] = scene(k, f"""
    <div id="hk-q">
      <div class="small">could it be</div>
      <div class="big">MENINGITIS?</div>
    </div>
    <div class="sym" id="hk-s1">FEVER</div>
    <div class="sym" id="hk-s2">TERRIBLE HEADACHE</div>
    <div class="sym" id="hk-s3">STIFF NECK</div>
    <div id="hk-pulse"></div>""", """
#hk-q { position:absolute; left:110px; right:110px; top:360px; text-align:center; }
#hk-q .small { font:700 52px/1 'Montserrat'; color:var(--grey); letter-spacing:.06em; }
#hk-q .big { font:900 118px/1.05 'Montserrat'; color:var(--teal); letter-spacing:-.02em; margin-top:18px; }
.sym { position:absolute; left:110px; right:110px; text-align:center; font:900 92px/1 'Montserrat'; color:var(--ink); }
#hk-s1 { top:690px; } #hk-s2 { top:820px; font-size:64px; } #hk-s3 { top:950px; }
#hk-pulse { position:absolute; left:340px; top:610px; width:400px; height:400px; border-radius:50%;
  background:radial-gradient(circle, rgba(214,40,57,.20), rgba(214,40,57,0) 70%); }
""", f"""
    tl.fromTo("#hk-q .big", {{scale:1}}, {{scale:1.04, duration:.5, yoyo:true, repeat:5, ease:"sine.inOut"}}, 0);
    [["#hk-s1",{wt(k,'Fever')}],["#hk-s2",{wt(k,'terrible')}],["#hk-s3",{wt(k,'stiff')}]].forEach(([s,t])=>
      tl.fromTo(s, {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.28, ease:"power4.out"}}, t));
    tl.fromTo("#hk-pulse", {{opacity:0, scale:.6}}, {{opacity:1, scale:1.5, duration:1.2, ease:"power2.out"}}, {wt(k,'could')});
    tl.to("#hk-q .big", {{color:"#d62839", duration:.3}}, {wt(k,'meningitis')});
""")

# 2 WHAT: one diagram that grows: brain -> three layers drawn around it -> they swell red.
k = "what"
rings = "".join(
    f'<circle id="wh-r{i}" cx="540" cy="700" r="{r}" fill="none" stroke="#007e8a" stroke-width="{sw}" '
    f'stroke-dasharray="{2*3.1416*r:.0f}" stroke-dashoffset="{2*3.1416*r:.0f}" transform="rotate(-90 540 700)"/>'
    for i, (r, sw) in enumerate([(262, 10), (288, 8), (312, 12)]))
scenes[k] = scene(k, kick(1, "WHAT IS IT") + f"""
    <svg id="wh-svg" width="1080" height="1120" viewBox="0 0 1080 1120" style="position:absolute;left:0;top:0">
      <line id="wh-lead" x1="712" y1="542" x2="770" y2="482" stroke="#1d4b51" stroke-width="4"/>
      <g transform="translate(81,150) scale(0.85)">
      <rect id="wh-cord" x="510" y="960" width="60" height="160" rx="22" fill="#eaf4f5" stroke="#007e8a" stroke-width="8"/>
      <g id="wh-brain">
        <ellipse cx="540" cy="700" rx="235" ry="215" fill="#f3e9ea"/>
        <path d="M360 640 q40 -60 100 -20 q30 -70 100 -30 q60 -50 110 10 q60 0 60 70 M380 760 q60 -40 110 0 q50 -40 110 0 q50 -30 90 10 M540 500 v410"
          fill="none" stroke="#c9a5aa" stroke-width="10" stroke-linecap="round"/>
      </g>
      <g id="wh-glow"><circle cx="540" cy="700" r="300" fill="none" stroke="#d62839" stroke-width="44" opacity=".22"/></g>
      {rings}
      </g>
    </svg>
    <div class="lab" id="wh-lm" style="left:600px;top:420px;">MENINGES</div>
    <div class="lab small" id="wh-lb" style="left:110px;right:110px;top:728px;text-align:center;color:#8a5a61">BRAIN</div>
    <div class="lab small" id="wh-ls" style="left:590px;top:1018px;">SPINAL CORD</div>""", """
.lab { position:absolute; font:900 54px/1 'Montserrat'; color:var(--ink); letter-spacing:.04em; }
.lab.small { font-size:34px; font-weight:800; letter-spacing:.16em; }
""", kick_in(f"#{k}-kick") + f"""
    tl.fromTo("#wh-brain", {{opacity:0, scale:.8, transformOrigin:"540px 700px"}}, {{opacity:1, scale:1, duration:.6, ease:"back.out(1.6)"}}, .1);
    tl.fromTo("#wh-lb", {{opacity:0}}, {{opacity:1, duration:.3}}, .5);
    tl.fromTo("#wh-cord", {{opacity:0}}, {{opacity:1, duration:.3}}, {wt(k,'spinal')-.2});
    tl.fromTo("#wh-ls", {{opacity:0, x:-20}}, {{opacity:1, x:0, duration:.3}}, {wt(k,'spinal')});
    ["#wh-r0","#wh-r1","#wh-r2"].forEach((s,i)=>tl.to(s, {{strokeDashoffset:0, duration:.7, ease:"power2.inOut"}}, {wt(k,'thin')}+i*.18));
    tl.fromTo("#wh-lead", {{opacity:0}}, {{opacity:1, duration:.2}}, {wt(k,'meninges')});
    tl.fromTo("#wh-lm", {{opacity:0, y:10}}, {{opacity:1, y:0, duration:.3}}, {wt(k,'meninges')});
    tl.to(["#wh-r0","#wh-r1","#wh-r2"], {{stroke:"#d62839", duration:.4}}, {wt(k,'swelling')});
    tl.fromTo("#wh-glow", {{opacity:0, scale:.95, transformOrigin:"540px 700px"}}, {{opacity:1, scale:1.05, duration:.5, yoyo:true, repeat:3, ease:"sine.inOut"}}, {wt(k,'swelling')});
""")

# 3 CAUSE: two bars (how common vs how deadly), then the 24-hour clock sweeps.
k = "cause"
C24 = 2 * 3.1416 * 150
scenes[k] = scene(k, kick(2, "WHAT CAUSES IT") + f"""
    <div class="row" id="ca-v"><div class="nm">VIRUSES</div><div class="bar"><i id="ca-vb"></i></div><div class="note">most cases · usually milder</div></div>
    <div class="row" id="ca-b" style="top:640px"><div class="nm" style="color:#d62839">BACTERIA</div><div class="bar"><i id="ca-bb" style="background:#d62839"></i></div><div class="note">most dangerous</div></div>
    <svg id="ca-clock" width="360" height="360" viewBox="0 0 360 360" style="position:absolute;left:360px;top:800px">
      <circle cx="180" cy="180" r="150" fill="none" stroke="#e7eef0" stroke-width="22"/>
      <circle id="ca-arc" cx="180" cy="180" r="150" fill="none" stroke="#d62839" stroke-width="22" stroke-linecap="round"
        stroke-dasharray="{C24:.0f}" stroke-dashoffset="{C24:.0f}" transform="rotate(-90 180 180)"/>
    </svg>
    <div id="ca-24"><b>24</b><span>HOURS</span></div>""", """
.row { position:absolute; left:150px; right:150px; top:450px; }
.nm { font:900 64px/1 'Montserrat'; color:var(--teal); }
.bar { height:34px; background:#e7eef0; border-radius:17px; margin-top:20px; overflow:hidden; }
.bar i { display:block; height:100%; width:100%; background:var(--teal); border-radius:17px; transform-origin:left center; }
.note { font:700 34px/1 'Montserrat'; color:var(--grey); margin-top:16px; }
#ca-24 { position:absolute; left:360px; top:800px; width:360px; height:360px; display:flex; flex-direction:column;
  align-items:center; justify-content:center; color:#d62839; }
#ca-24 b { font:900 130px/1 'Montserrat'; } #ca-24 span { font:800 34px/1 'Montserrat'; letter-spacing:.2em; margin-top:6px; }
""", kick_in(f"#{k}-kick") + f"""
    tl.fromTo("#ca-v", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.4, ease:"power3.out"}}, {wt(k,'Viruses')-.1});
    tl.fromTo("#ca-vb", {{scaleX:0}}, {{scaleX:.86, duration:.8, ease:"power2.out"}}, {wt(k,'most')});
    tl.fromTo("#ca-b", {{opacity:0, x:-40}}, {{opacity:1, x:0, duration:.4, ease:"power3.out"}}, {wt(k,'Bacteria')-.1});
    tl.fromTo("#ca-bb", {{scaleX:0}}, {{scaleX:.22, duration:.6, ease:"power2.out"}}, {wt(k,'dangerous')});
    tl.fromTo(["#ca-clock","#ca-24"], {{opacity:0, scale:.7, transformOrigin:"50% 50%"}}, {{opacity:1, scale:1, duration:.4, ease:"back.out(1.7)"}}, {wt(k,'kill')});
    tl.to("#ca-arc", {{strokeDashoffset:0, duration:1.5, ease:"none"}}, {wt(k,'twenty')});
""")

# 4 SIGNS: six signs stack up as they are said; the last one shows the glass test.
k = "signs"
signs = [("Fever", "SUDDEN HIGH FEVER"), ("headache", "SEVERE HEADACHE"), ("Stiff", "STIFF NECK"),
         ("Bright", "LIGHT HURTS THE EYES"), ("Confusion", "CONFUSION · VOMITING"), ("rash", "A RASH THAT WON'T FADE")]
rows = "\n".join(f'    <div class="sg" id="sg-{i}" style="top:{415+i*82}px"><em>{i+1}</em>{txt}</div>' for i, (_, txt) in enumerate(signs))
dots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b3202f"/>' for x, y, r in
               [(120, 110, 13), (165, 150, 10), (95, 170, 9), (190, 95, 11), (140, 205, 12), (215, 180, 9), (75, 120, 8), (175, 240, 8)])
scenes[k] = scene(k, kick(3, "KNOW THE SIGNS") + f"""
{rows}
    <svg id="sg-glass" width="200" height="200" viewBox="0 0 300 300" style="position:absolute;left:440px;top:910px" data-layout-allow-overflow>
      <rect x="20" y="20" width="260" height="260" rx="40" fill="#f6dcd3"/>{dots}
      <g id="sg-cup"><circle cx="150" cy="150" r="120" fill="rgba(200,235,240,.35)" stroke="#7fb6bd" stroke-width="10"/>
      <circle cx="115" cy="110" r="40" fill="rgba(255,255,255,.45)"/></g>
    </svg>""", """
.sg { position:absolute; left:110px; right:90px; font:800 50px/1 'Montserrat'; color:var(--ink); display:flex; align-items:center; }
.sg em { font-style:normal; width:66px; height:66px; border-radius:18px; background:var(--teal); color:#fff;
  display:flex; align-items:center; justify-content:center; font-size:36px; margin-right:28px; flex:none; }
#sg-5 em { background:#d62839; } #sg-5 { color:#b3202f; }
""", kick_in(f"#{k}-kick") + "\n".join(
    f'    tl.fromTo("#sg-{i}", {{opacity:0, x:60}}, {{opacity:1, x:0, duration:.32, ease:"power3.out"}}, {wt(k, w)-.05});'
    for i, (w, _) in enumerate(signs)) + f"""
    tl.fromTo("#sg-glass", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35}}, {wt(k,'rash')});
    tl.fromTo("#sg-cup", {{x:-160, y:-140}}, {{x:0, y:0, duration:.7, ease:"power2.out"}}, {wt(k,'glass')-.4});
""")

# 5 SPREAD: a crowd of dots; infection ripples out from one person.
k = "spread"
import math
people = []
for r in range(7):
    for c in range(7):
        x, y = 210 + c * 110, 430 + r * 80
        d = math.hypot(x - 540, y - 670)
        people.append((x, y, d))
dots = "\n".join(f'      <circle class="pp" id="sp-p{i}" cx="{x}" cy="{y}" r="24" fill="#c6d3d5"/>' for i, (x, y, _) in enumerate(people))
chips = [("coughs", "COUGHS", 150, 1100), ("sneezes", "SNEEZES", 560, 1100), ("kissing", "KISSING", 150, 1180), ("bottles", "SHARED BOTTLES", 470, 1180)]
infect = "\n".join(f'    tl.to("#sp-p{i}", {{attr:{{fill:"#d62839"}}, duration:.2}}, {wt(k,"spreads")+d/260:.2f});'
                   for i, (_, _, d) in enumerate(people) if d < 330)
scenes[k] = scene(k, kick(4, "HOW IT SPREADS") + f"""
    <svg width="1080" height="1120" viewBox="0 0 1080 1120" style="position:absolute;left:0;top:0">
      <circle id="sp-wave" cx="540" cy="670" r="40" fill="none" stroke="#d62839" stroke-width="6"/>
{dots}
    </svg>
    <div id="sp-chips">""" + "".join(f'<div class="chip" id="sp-{w}">{t}</div>' for w, t, x, y in chips) + "</div>", """
#sp-chips { position:absolute; left:110px; right:110px; top:960px; display:flex; flex-wrap:wrap; justify-content:center; gap:14px 16px; }
.chip { font:800 38px/1 'Montserrat'; color:#fff; background:var(--ink); padding:16px 26px; border-radius:40px; }
""", kick_in(f"#{k}-kick") + f"""
    tl.fromTo("#sp-wave", {{attr:{{r:30}}, opacity:1}}, {{attr:{{r:360}}, opacity:0, duration:1.6, ease:"power1.out"}}, {wt(k,'spreads')});
{infect}
""" + "\n".join(f'    tl.fromTo("#sp-{w}", {{opacity:0, scale:.6}}, {{opacity:1, scale:1, duration:.3, ease:"back.out(2)"}}, {wt(k,w)-.05});' for w, *_ in chips))

# 6 PROTECT: three actions, each ticked as it is said.
k = "protect"
acts = [("vaccinated", "GET VACCINATED"), ("share", "DON'T SHARE DRINKS"), ("Wash", "WASH YOUR HANDS")]
rows = "\n".join(f"""    <div class="pr" id="pr-{i}" style="top:{470+i*200}px">
      <svg width="110" height="110" viewBox="0 0 110 110"><rect x="5" y="5" width="100" height="100" rx="28" fill="#007e8a"/>
      <path id="pr-t{i}" d="M30 57 l18 18 l34 -38" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="90" stroke-dashoffset="90"/></svg>
      <span>{t}</span></div>""" for i, (_, t) in enumerate(acts))
scenes[k] = scene(k, kick(5, "PROTECT YOURSELF") + "\n" + rows, """
.pr { position:absolute; left:120px; right:80px; display:flex; align-items:center; }
.pr span { font:900 58px/1.1 'Montserrat'; color:var(--ink); margin-left:36px; }
""", kick_in(f"#{k}-kick") + "\n" + "\n".join(
    f'    tl.fromTo("#pr-{i}", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35, ease:"power3.out"}}, {wt(k,w)-.35});\n'
    f'    tl.to("#pr-t{i}", {{strokeDashoffset:0, duration:.35, ease:"power2.out"}}, {wt(k,w)});' for i, (w, _) in enumerate(acts)))

# 7 ACT: red alarm; the call to action.
k = "act"
scenes[k] = scene(k, f"""
    <div id="ac-bg"></div>
    <div class="ln" id="ac-1" style="top:420px;font-size:70px">SEE THE SIGNS?</div>
    <div class="ln" id="ac-2" style="top:540px;font-size:136px;line-height:1">DON'T<br>WAIT.</div>
    <div class="ln" id="ac-3" style="top:900px;font-size:52px;line-height:1.35">GO TO THE<br><u>EMERGENCY ROOM</u><br>NOW</div>
    <div class="ln" id="ac-4" style="top:1135px;font-size:44px;font-weight:700">Fast treatment saves lives.</div>""", """
#ac-bg { position:absolute; inset:0; background:#d62839; }
.ln { position:absolute; left:130px; right:130px; text-align:center; font-weight:900; color:#fff; font-family:'Montserrat'; }
.ln u { text-decoration:none; background:#fff; color:#d62839; padding:0 12px; }
""", f"""
    tl.fromTo("#ac-bg", {{opacity:0}}, {{opacity:1, duration:.25}}, 0);
    tl.to("#ac-bg", {{opacity:.86, duration:.35, yoyo:true, repeat:7, ease:"sine.inOut"}}, .3);
    tl.fromTo("#ac-1", {{opacity:0, y:20}}, {{opacity:1, y:0, duration:.3}}, {wt(k,'See')-.1});
    tl.fromTo("#ac-2", {{opacity:0, scale:1.5}}, {{opacity:1, scale:1, duration:.3, ease:"power4.out"}}, {wt(k,'Do')});
    tl.fromTo("#ac-3", {{opacity:0, y:30}}, {{opacity:1, y:0, duration:.35}}, {wt(k,'Go')});
    tl.fromTo("#ac-4", {{opacity:0}}, {{opacity:1, duration:.4}}, {wt(k,'Fast')});
""")

# 8 END: the school's logo.
scenes["end"] = scene("end", """
    <img id="en-logo" src="assets/img/logo.jpg" alt="">
    <div id="en-name">Gifted Students School · Basra</div>
    <div id="en-tag">Share this. It could save a life.</div>""", """
#en-logo { position:absolute; left:290px; top:380px; width:500px; height:500px; object-fit:contain; }
#en-name { position:absolute; left:110px; right:110px; top:930px; text-align:center; font:900 44px/1.2 'Montserrat'; color:var(--slate); }
#en-tag { position:absolute; left:110px; right:110px; top:1020px; text-align:center; font:700 38px/1.2 'Montserrat'; color:var(--grey); }
""", """
    tl.fromTo("#en-logo", {opacity:0, scale:.85}, {opacity:1, scale:1, duration:.6, ease:"back.out(1.5)"}, .1);
    tl.fromTo("#en-name", {opacity:0, y:20}, {opacity:1, y:0, duration:.4, ease:"power3.out"}, .5);
    tl.fromTo("#en-tag", {opacity:0}, {opacity:1, duration:.4}, .9);
""")

# CAPTIONS: groups of up to 4 words, broken at sentence ends; the spoken word turns teal.
# word boundaries carry no punctuation: break on the text's own punctuation instead
groups = []
for k in ORDER:
    toks = VO[k]["text"].split()
    ws = VO[k]["words"]
    assert len(toks) == len(ws), (k, len(toks), len(ws))
    cur = []
    for tok, w in zip(toks, ws):
        cur.append((tok, w))
        if len(cur) == 4 or re.search(r"[.?!,]$", tok) or w is ws[-1]:
            groups.append((k, cur)); cur = []
cap_html, cap_js = [], []
for gi, (k, ws) in enumerate(groups):
    off = starts[k] + LEAD
    s = round(off + ws[0][1]["s"] - 0.08, 3)
    nxt = groups[gi + 1] if gi + 1 < len(groups) else None
    e = round(off + ws[-1][1]["e"] + 0.25, 3)
    if nxt:
        ns = starts[nxt[0]] + LEAD + nxt[1][0][1]["s"] - 0.08
        e = round(min(e, ns), 3) if nxt[0] == k else e
    spans = " ".join(f'<span id="cw{gi}-{j}">{tok.rstrip(",.")}</span>' for j, (tok, _) in enumerate(ws))
    cap_html.append(f'    <div class="cg" id="cg{gi}"><div class="pill">{spans}</div></div>')
    cap_js.append(f'    tl.set("#cg{gi}", {{opacity:1, visibility:"visible"}}, {s});')
    cap_js.append(f'    tl.fromTo("#cg{gi} .pill", {{y:14}}, {{y:0, duration:.18, ease:"power2.out"}}, {s});')
    for j, (_, w) in enumerate(ws):
        cap_js.append(f'    tl.set("#cw{gi}-{j}", {{color:"#007e8a"}}, {round(off + w["s"], 3)});')
        if j: cap_js.append(f'    tl.set("#cw{gi}-{j-1}", {{color:"#1d4b51"}}, {round(off + w["s"], 3)});')
    cap_js.append(f'    tl.set("#cg{gi}", {{opacity:0, visibility:"hidden"}}, {e});')
captions = f"""<template>
  <style>
#root {{ position:absolute; inset:0; }}
.cg {{ position:absolute; left:110px; right:110px; top:1140px; text-align:center; opacity:0; visibility:hidden; overflow:visible; }}
.pill {{ display:inline-block; background:#fff; color:#1d4b51; font:800 50px/1.25 'Montserrat'; padding:14px 30px 16px;
  border-radius:22px; box-shadow:0 6px 0 rgba(0,126,138,.25); max-width:860px; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

os.makedirs("compositions", exist_ok=True)
for k, html in scenes.items():
    open(f"compositions/{k}.html", "w", encoding="utf-8").write(html)
open("compositions/captions.html", "w", encoding="utf-8").write(captions)

hosts, audio, z = [], [], 2
for k in ORDER + ["end"]:
    d = VO[k]["slot"] if k in VO else END
    hosts.append(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{starts[k]}" '
                 f'data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>')
for k in ORDER:
    audio.append(f'      <audio id="vo-{k}" class="clip" src="assets/audio/vo_{k}.mp3" data-start="{round(starts[k]+LEAD,3)}" data-duration="{VO[k]["dur"]}" data-track-index="3" data-volume="1"></audio>')
for i, k in enumerate(ORDER[1:] + ["end"]):
    audio.append(f'      <audio id="sfx-{i}" class="clip" src="assets/audio/whoosh-short.mp3" data-start="{max(0, starts[k]-0.15):.3f}" data-duration="2.6" data-track-index="{5+i%2}" data-volume="0.35"></audio>')

index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --teal:#007e8a; --grey:#909090; --slate:#487e84; --ink:#1d4b51; }}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ margin:0; width:{W}px; height:{H}px; overflow:hidden; background:#fff; }}
      #main {{ width:100%; height:100%; position:relative; }}
      #bg {{ position:absolute; inset:0; background:linear-gradient(180deg,#ffffff 0%,#f1f7f8 100%); }}
    </style>
  </head>
  <body>
    <div id="main" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="bg"><svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
        <path d="M0 1500 C 260 1420 420 1600 1080 1460 L1080 1920 L0 1920 Z" fill="#007e8a" opacity=".07"/>
        <path d="M0 1620 C 300 1560 640 1720 1080 1600 L1080 1920 L0 1920 Z" fill="#007e8a" opacity=".09"/>
        <path d="M0 1760 C 380 1700 700 1820 1080 1740 L1080 1920 L0 1920 Z" fill="#909090" opacity=".08"/></svg></div>
      <div id="badge" data-composition-id="badge" data-composition-src="compositions/badge.html" data-start="0" data-duration="{starts['end']}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:20"></div>
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{starts['end']}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:30"></div>
{chr(10).join(audio)}
      <audio id="music" class="clip" src="assets/audio/track.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="4" data-volume="0.13" data-fade-in="0.5" data-fade-out="2.5"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("compositions/badge.html", "w", encoding="utf-8").write(scene("badge", """
    <div id="bd-row"><img id="bd-logo" src="assets/img/logo.jpg" alt=""><span id="bd-name">GIFTED STUDENTS SCHOOL<br>BASRA</span></div>""", """
#bd-row { position:absolute; left:110px; right:110px; top:232px; display:flex; align-items:center; justify-content:center; }
#bd-logo { width:96px; height:96px; object-fit:contain; border-radius:50%; background:#fff; box-shadow:0 2px 10px rgba(0,0,0,.08); }
#bd-name { font:800 28px/1.2 'Montserrat', sans-serif; color:#487e84; margin-left:18px; letter-spacing:.03em; }
""", f"    tl.fromTo('#bd-row', {{opacity:0}}, {{opacity:1, duration:.3}}, 0);\n    tl.to('#bd-name', {{color:'#ffffff', duration:.25}}, {starts['act']});\n    tl.to('#bd-name', {{color:'#487e84', duration:.01}}, {starts['end']-.02});"))
open("index.html", "w", encoding="utf-8").write(index)
print("total", TOTAL, "s;", len(groups), "caption groups;", {k: starts[k] for k in starts})
