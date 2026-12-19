# v2 (detailed + 3D). Builds index.html + compositions/*.html from tools/vo.json and tools/stage3d.js.
# Run from the project folder:  python tools/build.py      (v1 flat version: tools/build_v1.py)
import json, math, os, re

VO = {o["key"]: o for o in json.load(open("tools/vo.json"))}
ORDER = ["hook", "what", "layers", "infect", "cause", "risk", "spread", "signs", "babies", "diagnose", "treat", "protect", "act"]
LEAD, END = 0.25, 3.8
TAILS = {"babies": 0.9, "signs": 0.9, "what": 0.6, "layers": 0.7, "infect": 1.7, "cause": 0.5, "diagnose": 1.1, "treat": 0.6}
W, H = 1080, 1920
FONT = "'Montserrat', sans-serif"

starts, t = {}, 0.0
for k in ORDER:
    starts[k] = round(t, 3)
    VO[k]["slot"] = round(LEAD + VO[k]["dur"] + TAILS.get(k, 0.45), 3)
    t += VO[k]["slot"]
starts["end"] = round(t, 3)
TOTAL = round(t + END, 3)

def norm(s): return re.sub(r"\W", "", s).lower()
def wt(key, word, nth=0):
    """Scene-local start time of a spoken word (nth match)."""
    hits = [w for w in VO[key]["words"] if norm(w["w"]) == word.lower()]
    return round(LEAD + hits[nth]["s"], 3)
def gt(key, word, nth=0): return round(starts[key] + wt(key, word, nth), 3)   # film time

BASE_CSS = f"""
#root {{ position:absolute; inset:0; font-family:{FONT}; color:var(--ink); overflow:hidden; }}
.kick {{ position:absolute; left:110px; right:110px; top:350px; text-align:center; font:800 34px/1 {FONT};
  letter-spacing:.22em; color:var(--teal); }}
.kick b {{ color:var(--grey); font-weight:800; margin-right:18px; }}
.chip {{ display:inline-block; font:800 36px/1 {FONT}; color:#fff; background:var(--ink); padding:16px 24px; border-radius:40px; }}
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

KICK = {"what": (1, "WHAT IS IT"), "layers": (2, "THE THREE LAYERS"), "infect": (3, "THE INFECTION"), "cause": (4, "WHAT CAUSES IT"),
        "risk": (5, "WHO IS AT RISK"), "spread": (6, "HOW IT SPREADS"), "signs": (7, "KNOW THE SIGNS"), "babies": (8, "SIGNS IN BABIES"),
        "diagnose": (9, "HOW DOCTORS CHECK"), "treat": (10, "TREATMENT"), "protect": (11, "PROTECT YOURSELF")}
def kick(k):
    n, label = KICK[k]
    return f'    <div class="kick" id="{k}-kick"><b>{n:02d}</b>{label}</div>'
def kick_in(k):
    return f'    tl.fromTo("#{k}-kick", {{opacity:0, y:-20}}, {{opacity:1, y:0, duration:.45, ease:"power3.out"}}, 0.05);'
def pop(sel, at, frm="opacity:0, y:30", to="opacity:1, y:0", d=.35, ease="power3.out"):
    return f'    tl.fromTo("{sel}", {{{frm}}}, {{{to}, duration:{d}, ease:"{ease}"}}, {at});'

def person(c, s=64):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="30" cy="16" r="11" fill="{c}"/>'
            f'<path d="M10 58 q0 -28 20 -28 q20 0 20 28 z" fill="{c}"/></svg>')
def person_g(x, y, s, c):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="30" cy="16" r="11" fill="{c}"/>'
            f'<path d="M10 58 q0 -28 20 -28 q20 0 20 28 z" fill="{c}"/></g>')

scenes = {}

# ---------- 2D scenes ----------
k = "hook"
scenes[k] = scene(k, """
    <div id="hk-q"><div class="small">could it be</div><div class="big">MENINGITIS?</div></div>
    <div class="sym" id="hk-s1">FEVER</div>
    <div class="sym" id="hk-s2">TERRIBLE HEADACHE</div>
    <div class="sym" id="hk-s3">STIFF NECK</div>
    <div id="hk-clock">EVERY HOUR COUNTS</div>
    <div id="hk-pulse"></div>""", """
#hk-q { position:absolute; left:110px; right:110px; top:360px; text-align:center; }
#hk-q .small { font:700 52px/1 'Montserrat'; color:var(--grey); letter-spacing:.06em; }
#hk-q .big { font:900 118px/1.05 'Montserrat'; color:var(--teal); letter-spacing:-.02em; margin-top:18px; }
.sym { position:absolute; left:110px; right:110px; text-align:center; font:900 92px/1 'Montserrat'; color:var(--ink); }
#hk-s1 { top:660px; } #hk-s2 { top:790px; font-size:64px; } #hk-s3 { top:900px; }
#hk-clock { position:absolute; left:110px; right:110px; top:1030px; text-align:center; font:800 40px/1 'Montserrat'; color:#d62839; letter-spacing:.14em; }
#hk-pulse { position:absolute; left:340px; top:590px; width:400px; height:400px; border-radius:50%;
  background:radial-gradient(circle, rgba(214,40,57,.20), rgba(214,40,57,0) 70%); }
""", f"""
    tl.fromTo("#hk-q .big", {{scale:1}}, {{scale:1.04, duration:.5, yoyo:true, repeat:5, ease:"sine.inOut"}}, 0);
    [["#hk-s1",{wt(k,'fever')}],["#hk-s2",{wt(k,'terrible')}],["#hk-s3",{wt(k,'stiff')}]].forEach(([s,t])=>
      tl.fromTo(s, {{opacity:0, scale:1.6}}, {{opacity:1, scale:1, duration:.28, ease:"power4.out"}}, t));
    tl.fromTo("#hk-pulse", {{opacity:0, scale:.6}}, {{opacity:1, scale:1.5, duration:1.2, ease:"power2.out"}}, {wt(k,'could')});
    tl.to("#hk-q .big", {{color:"#d62839", duration:.3}}, {wt(k,'meningitis')});
{pop('#hk-clock', wt(k,'every'), 'opacity:0, scale:1.3', 'opacity:1, scale:1', .4)}
""")

# 3D chapters: the stage draws the picture and the labels; these scenes hold the chapter heading.
for k in ["what", "layers", "infect", "diagnose"]:
    scenes[k] = scene(k, kick(k), "", kick_in(k))

k = "cause"
C24 = 2 * math.pi * 62
scenes[k] = scene(k, kick(k) + f"""
    <div class="cz" id="ca-v" style="top:468px"><div class="nm">VIRUSES</div><div class="nt">most cases</div><div class="nt">people usually recover</div></div>
    <div class="cz" id="ca-b" style="top:722px"><div class="nm" style="color:#b3202f">BACTERIA</div><div class="nt">rarer</div><div class="nt" style="color:#b3202f">far more dangerous</div></div>
    <div id="ca-row">
      <svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="62" fill="none" stroke="#e7eef0" stroke-width="16"/>
        <circle id="ca-arc" cx="75" cy="75" r="62" fill="none" stroke="#d62839" stroke-width="16" stroke-linecap="round"
        stroke-dasharray="{C24:.0f}" stroke-dashoffset="{C24:.0f}" transform="rotate(-90 75 75)"/>
        <text x="75" y="88" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="40" fill="#d62839">24h</text></svg>
      <div><div class="sm">CAN KILL WITHIN</div><div class="lg">24 HOURS</div></div>
    </div>""", """
.cz { position:absolute; left:430px; right:110px; }
.nm { font:900 60px/1 'Montserrat'; color:var(--teal); margin-bottom:12px; }
.nt { font:700 34px/1.3 'Montserrat'; color:var(--grey); }
#ca-row { position:absolute; left:150px; right:110px; top:950px; display:flex; align-items:center; gap:30px; }
#ca-row .sm { font:800 32px/1 'Montserrat'; color:var(--grey); letter-spacing:.1em; }
#ca-row .lg { font:900 70px/1.1 'Montserrat'; color:#d62839; }
""", kick_in(k) + "\n" + pop("#ca-v", wt(k, 'viruses') - .1, "opacity:0, x:40", "opacity:1, x:0") + "\n"
    + pop("#ca-b", wt(k, 'bacteria') - .1, "opacity:0, x:40", "opacity:1, x:0") + "\n"
    + pop("#ca-row", wt(k, 'kill') - .1) + f"""
    tl.to("#ca-arc", {{strokeDashoffset:0, duration:1.4, ease:"none"}}, {wt(k,'twenty')});
""")

k = "risk"
icons = {
    "baby": '<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="60" r="34" fill="#007e8a"/><path d="M45 136 q0 -44 30 -44 q30 0 30 44 z" fill="#007e8a"/><circle cx="75" cy="30" r="9" fill="#d62839"/></svg>',
    "teen": '<svg width="150" height="150" viewBox="0 0 150 150">' + person_g(15, 10, 2, "#007e8a") + '</svg>',
    "crowd": '<svg width="150" height="150" viewBox="0 0 150 150">' + "".join(
        person_g(x, y, s, c) for x, y, s, c in [(0, 40, 1.4, "#7fb6bd"), (66, 40, 1.4, "#7fb6bd"), (30, 20, 1.6, "#007e8a")]) + '</svg>',
}
rows = [("baby", "BABIES", "under 1 year old", "babies"), ("teen", "TEENS &amp; YOUNG ADULTS", "about 15 to 24", "teenagers"),
        ("crowd", "CROWDED PLACES", "dorms · camps · pilgrimages", "crowded")]
scenes[k] = scene(k, kick(k) + "\n" + "\n".join(
    f'    <div class="rk" id="rk-{i}" style="top:{440+i*210}px"><div class="ic">{icons[ic]}</div><div><div class="t">{t1}</div><div class="s">{t2}</div></div></div>'
    for i, (ic, t1, t2, _) in enumerate(rows)) + '\n    <div id="rk-any">ANYONE CAN GET IT</div>', """
.rk { position:absolute; left:110px; right:110px; display:flex; align-items:center; gap:34px; }
.rk .ic { width:170px; height:170px; border-radius:40px; background:#e6f2f3; display:flex; align-items:center; justify-content:center; flex:none; }
.rk .t { font:900 50px/1.1 'Montserrat'; color:var(--ink); }
.rk .s { font:700 32px/1.3 'Montserrat'; color:var(--grey); margin-top:8px; }
#rk-any { position:absolute; left:110px; right:110px; top:1065px; text-align:center; font:800 34px/1 'Montserrat'; color:var(--teal); letter-spacing:.14em; }
""", kick_in(k) + "\n" + pop("#rk-any", wt(k, 'anyone')) + "\n" + "\n".join(
    pop(f"#rk-{i}", wt(k, w) - .15, "opacity:0, x:60", "opacity:1, x:0") for i, (*_, w) in enumerate(rows)))

k = "spread"
people = []
for r in range(7):
    for c in range(7):
        x, y = 210 + c * 110, 440 + r * 80
        people.append((x, y, math.hypot(x - 540, y - 680)))
dots = "\n".join(f'      <circle id="sp-p{i}" cx="{x}" cy="{y}" r="24" fill="#c6d3d5"/>' for i, (x, y, _) in enumerate(people))
chips = [("coughs", "COUGHS"), ("sneezes", "SNEEZES"), ("kissing", "KISSING"), ("cups", "SHARED CUPS &amp; BOTTLES")]
infect = "\n".join(f'    tl.to("#sp-p{i}", {{attr:{{fill:"#d62839"}}, duration:.2}}, {wt(k,"spread")+d/260:.2f});'
                   for i, (_, _, d) in enumerate(people) if d < 330)
scenes[k] = scene(k, kick(k) + f"""
    <svg width="1080" height="1120" viewBox="0 0 1080 1120" style="position:absolute;left:0;top:0">
      <circle id="sp-wave" cx="540" cy="680" r="40" fill="none" stroke="#d62839" stroke-width="6"/>
{dots}
    </svg>
    <div id="sp-chips">""" + "".join(f'<div class="chip" id="sp-{w}">{t}</div>' for w, t in chips) + "</div>", """
#sp-chips { position:absolute; left:110px; right:110px; top:965px; display:flex; flex-wrap:wrap; justify-content:center; gap:14px 16px; }
""", kick_in(k) + f"""
    tl.fromTo("#sp-wave", {{attr:{{r:30}}, opacity:1}}, {{attr:{{r:360}}, opacity:0, duration:1.6, ease:"power1.out"}}, {wt(k,'spread')});
{infect}
""" + "\n".join(pop(f"#sp-{w}", wt(k, w) - .05, "opacity:0, scale:.6", "opacity:1, scale:1", .3, "back.out(2)") for w, _ in chips))

def checklist(k, items, top=420, step=82, red_last=False):
    rows = "\n".join(f'    <div class="sg" id="{k}-{i}" style="top:{top+i*step}px"><em>{i+1}</em>{txt}</div>' for i, (_, txt) in enumerate(items))
    css = """
.sg { position:absolute; left:110px; right:90px; font:800 48px/1 'Montserrat'; color:var(--ink); display:flex; align-items:center; }
.sg em { font-style:normal; width:64px; height:64px; border-radius:18px; background:var(--teal); color:#fff;
  display:flex; align-items:center; justify-content:center; font-size:34px; margin-right:28px; flex:none; }
"""
    if red_last: css += f"#{k}-{len(items)-1} em {{ background:#d62839; }} #{k}-{len(items)-1} {{ color:#b3202f; }}\n"
    js = "\n".join(pop(f"#{k}-{i}", wt(k, w) - .05, "opacity:0, x:60", "opacity:1, x:0", .32) for i, (w, _) in enumerate(items))
    return rows, css, js

k = "signs"
items = [("fever", "SUDDEN HIGH FEVER"), ("headache", "SEVERE HEADACHE"), ("stiff", "STIFF NECK"),
         ("bright", "LIGHT HURTS THE EYES"), ("confusion", "CONFUSION · SLEEPINESS"), ("vomiting", "VOMITING"), ("rash", "A RASH THAT WON'T FADE")]
rows, css, js = checklist(k, items, 410, 76, True)
gdots = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b3202f"/>' for x, y, r in
                [(120, 110, 13), (165, 150, 10), (95, 170, 9), (190, 95, 11), (140, 205, 12), (215, 180, 9), (75, 120, 8), (175, 240, 8)])
scenes[k] = scene(k, kick(k) + "\n" + rows + f"""
    <div id="sg-gl">
      <svg width="190" height="190" viewBox="0 0 300 300">
        <rect x="20" y="20" width="260" height="260" rx="40" fill="#f6dcd3"/>{gdots}
        <g id="sg-cup"><circle cx="150" cy="150" r="120" fill="rgba(200,235,240,.35)" stroke="#7fb6bd" stroke-width="10"/><circle cx="115" cy="110" r="40" fill="rgba(255,255,255,.45)"/></g>
      </svg>
      <div><div class="g1">THE GLASS TEST</div><div class="g2">press a glass on the rash.<br>If the spots stay: <b>emergency</b>.</div></div>
    </div>""", css + """
#sg-gl { position:absolute; left:110px; right:110px; top:945px; display:flex; align-items:center; gap:26px; }
#sg-gl .g1 { font:900 38px/1 'Montserrat'; color:#b3202f; margin-bottom:10px; }
#sg-gl .g2 { font:700 28px/1.3 'Montserrat'; color:var(--ink); } #sg-gl b { color:#b3202f; }
""", kick_in(k) + "\n" + js + "\n" + pop("#sg-gl", wt(k, 'rash') - .1) + f"""
    tl.fromTo("#sg-cup", {{x:-160, y:-140}}, {{x:0, y:0, duration:.7, ease:"power2.out"}}, {wt(k,'glass')-.4});
""")

k = "babies"
items = [("bulging", "BULGING SOFT SPOT"), ("floppy", "FLOPPY BODY"), ("refusing", "REFUSING TO FEED"), ("high", "HIGH-PITCHED CRY")]
rows, css, js = checklist(k, items, 450, 110)
scenes[k] = scene(k, kick(k) + "\n" + rows + '\n    <div id="bb-note">Babies can\'t tell you. Watch closely.</div>', css + """
#bb-note { position:absolute; left:110px; right:110px; top:950px; text-align:center; font:700 36px/1.3 'Montserrat'; color:var(--grey); }
""", kick_in(k) + "\n" + js + "\n" + pop("#bb-note", wt(k, 'look')))

k = "treat"
six = "".join(f'<span class="pp" id="tr-6-{i}">{person("#c6d3d5", 70)}</span>' for i in range(6))
five = "".join(f'<span class="pp" id="tr-5-{i}">{person("#c6d3d5", 70)}</span>' for i in range(5))
scenes[k] = scene(k, kick(k) + f"""
    <div id="tr-ab"><div class="a">ANTIBIOTICS</div><div class="b">through a drip · as fast as possible</div></div>
    <div class="tr" id="tr-r6" style="top:640px"><div class="n">1 in 6</div><div class="ppl">{six}</div><div class="l">die, even with treatment</div></div>
    <div class="tr" id="tr-r5" style="top:840px"><div class="n">1 in 5</div><div class="ppl">{five}</div><div class="l">survivors live with lasting damage</div></div>
    <div id="tr-chips"><div class="chip" id="tr-c0">HEARING LOSS</div><div class="chip" id="tr-c1">SEIZURES</div><div class="chip" id="tr-c2">BRAIN DAMAGE</div></div>""", """
#tr-ab { position:absolute; left:110px; right:110px; top:430px; text-align:center; background:#e6f2f3; border-radius:30px; padding:26px 20px; }
#tr-ab .a { font:900 64px/1 'Montserrat'; color:var(--teal); } #tr-ab .b { font:700 32px/1.2 'Montserrat'; color:var(--ink); margin-top:10px; }
.tr { position:absolute; left:110px; right:110px; }
.tr .n { font:900 62px/1 'Montserrat'; color:var(--ink); display:inline-block; vertical-align:middle; width:240px; }
.tr .ppl { display:inline-flex; vertical-align:middle; gap:4px; }
.tr .l { font:700 32px/1.2 'Montserrat'; color:var(--grey); margin-top:14px; }
.pp { display:inline-block; }
#tr-chips { position:absolute; left:110px; right:110px; top:1015px; display:flex; justify-content:center; gap:12px; }
#tr-chips .chip { font-size:28px; padding:14px 18px; background:#b3202f; }
""", kick_in(k) + "\n" + pop("#tr-ab", wt(k, 'antibiotics') - .2, "opacity:0, scale:.9", "opacity:1, scale:1", .4, "back.out(1.6)") + "\n"
    + pop("#tr-r6", wt(k, 'one') - .2) + "\n" + pop("#tr-r5", wt(k, 'one', 1) - .2) + f"""
    tl.to("#tr-6-0 path, #tr-6-0 circle", {{attr:{{fill:"#d62839"}}, duration:.25}}, {wt(k,'die')});
    tl.to("#tr-5-0 path, #tr-5-0 circle", {{attr:{{fill:"#e08a1e"}}, duration:.25}}, {wt(k,'survivors')});
""" + "\n".join(pop(f"#tr-c{i}", wt(k, w) - .05, "opacity:0, scale:.6", "opacity:1, scale:1", .3, "back.out(2)") for i, w in enumerate(["hearing", "seizures", "damage"])))

k = "protect"
vacc = [("hib", "Hib"), ("pneumococcus", "PNEUMOCOCCUS"), ("meningococcus", "MENINGOCOCCUS")]
acts = [("share", "DON'T SHARE DRINKS"), ("cover", "COVER YOUR COUGHS"), ("wash", "WASH YOUR HANDS")]
rows = "\n".join(f"""    <div class="pr" id="pr-{i}" style="top:{700+i*130}px">
      <svg width="90" height="90" viewBox="0 0 110 110"><rect x="5" y="5" width="100" height="100" rx="28" fill="#007e8a"/>
      <path id="pr-t{i}" d="M30 57 l18 18 l34 -38" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="90" stroke-dashoffset="90"/></svg>
      <span>{t}</span></div>""" for i, (_, t) in enumerate(acts))
scenes[k] = scene(k, kick(k) + f"""
    <div id="pv-h"><svg width="70" height="70" viewBox="0 0 70 70"><path d="M35 4 l26 10 v18 c0 18 -12 30 -26 34 c-14 -4 -26 -16 -26 -34 v-18 z" fill="#007e8a"/><path d="M24 36 l8 8 l15 -17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>VACCINES</div>
    <div id="pv-c">""" + "".join(f'<div class="chip" id="pv-{w}">{t}</div>' for w, t in vacc) + "</div>\n" + rows, """
#pv-h { position:absolute; left:110px; right:110px; top:430px; display:flex; align-items:center; justify-content:center; gap:20px; font:900 64px/1 'Montserrat'; color:var(--teal); }
#pv-c { position:absolute; left:110px; right:110px; top:540px; display:flex; flex-wrap:wrap; justify-content:center; gap:12px; }
#pv-c .chip { background:var(--teal); font-size:32px; }
.pr { position:absolute; left:150px; right:110px; display:flex; align-items:center; }
.pr span { font:900 48px/1.1 'Montserrat'; color:var(--ink); margin-left:30px; }
""", kick_in(k) + "\n" + pop("#pv-h", wt(k, 'vaccines') - .1) + "\n"
    + "\n".join(pop(f"#pv-{w}", wt(k, w) - .05, "opacity:0, scale:.6", "opacity:1, scale:1", .3, "back.out(2)") for w, _ in vacc) + "\n"
    + "\n".join(pop(f"#pr-{i}", wt(k, w) - .35) + f'\n    tl.to("#pr-t{i}", {{strokeDashoffset:0, duration:.35, ease:"power2.out"}}, {wt(k,w)});' for i, (w, _) in enumerate(acts)))

k = "act"
scenes[k] = scene(k, """
    <div id="ac-bg"></div>
    <div class="ln" id="ac-1" style="top:420px;font-size:70px">SEE THE SIGNS?</div>
    <div class="ln" id="ac-2" style="top:540px;font-size:136px;line-height:1">DON'T<br>WAIT.</div>
    <div class="ln" id="ac-3" style="top:900px;font-size:52px;line-height:1.35">GO TO THE<br><u>EMERGENCY ROOM</u><br>NOW</div>""", """
#ac-bg { position:absolute; inset:0; background:#d62839; }
.ln { position:absolute; left:130px; right:130px; text-align:center; font-weight:900; color:#fff; font-family:'Montserrat'; }
.ln u { text-decoration:none; background:#fff; color:#d62839; padding:0 12px; }
""", f"""
    tl.fromTo("#ac-bg", {{opacity:0}}, {{opacity:1, duration:.25}}, 0);
    tl.to("#ac-bg", {{opacity:.86, duration:.35, yoyo:true, repeat:7, ease:"sine.inOut"}}, .3);
{pop('#ac-1', wt(k,'see') - .1, 'opacity:0, y:20', 'opacity:1, y:0', .3)}
{pop('#ac-2', wt(k,'do'), 'opacity:0, scale:1.5', 'opacity:1, scale:1', .3, 'power4.out')}
{pop('#ac-3', wt(k,'go'))}
""")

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

# ---------- 3D stage ----------
def on_ell(d, s):
    n = math.sqrt(sum(x * x for x in d)); E = (1.0, 0.82, 1.18)
    return [round(d[i] / n * E[i] * s, 4) for i in range(3)]
def end_of(k): return round(starts[k] + VO[k]["slot"] - 0.05, 3)
LAB = [  # id, text, space, anchor, pill x, y, side (l = pill left of anchor), t0, t1, red
    ("lb-men", "MENINGES", "brain", on_ell((0.25, 0.85, 0.45), 1.17), 640, 430, "r", gt("what", "meninges") + .6, end_of("what"), 0),
    ("lb-brn", "BRAIN", "brain", on_ell((0.6, 0.2, 0.75), 1.0), 110, 1010, "l", gt("what", "brain"), end_of("what"), 0),
    ("lb-crd", "SPINAL CORD", "brain", [0, -1.55, -0.45], 620, 1010, "r", gt("what", "spinal"), end_of("what"), 0),
    ("lb-dur", "DURA MATER", "brain", on_ell((-0.55, 0.45, 0.7), 1.17), 110, 430, "l", gt("layers", "dura"), end_of("layers"), 0),
    ("lb-ara", "ARACHNOID", "brain", on_ell((-0.15, 0.5, 0.85), 1.11), 110, 515, "l", gt("layers", "arachnoid"), end_of("layers"), 0),
    ("lb-pia", "PIA MATER", "brain", on_ell((0.5, 0.3, 0.8), 1.0), 660, 430, "r", gt("layers", "pia"), end_of("layers"), 0),
    ("lb-csf", "CEREBROSPINAL FLUID", "brain", on_ell((0.62, -0.1, 0.78), 1.08), 470, 1010, "r", gt("layers", "cerebrospinal"), end_of("layers"), 0),
    ("lb-grm", "BACTERIA", "germ", [0], 660, 430, "r", gt("infect", "germs") + 3.0, end_of("infect"), 1),
    ("lb-swl", "SWELLING", "brain", on_ell((-0.55, 0.2, 0.8), 1.2), 110, 1010, "l", gt("infect", "swell") + .3, end_of("infect"), 1),
    ("lb-vrt", "VERTEBRA", "spine", [0, 0.72, 0.45], 110, 450, "l", gt("diagnose", "lumbar"), end_of("diagnose"), 0),
    ("lb-end", "SPINAL CORD ENDS", "spine", [0, 0.42, -0.52], 560, 430, "r", gt("diagnose", "ends") - .2, end_of("diagnose"), 0),
    ("lb-ndl", "THIN NEEDLE", "needle", [0, 0, -1.9], 640, 1010, "r", gt("diagnose", "needle") + .6, end_of("diagnose"), 0),
    ("lb-fld", "SPINAL FLUID SAMPLE", "needle", [0, 0, 0], 110, 1010, "l", gt("diagnose", "fluid"), end_of("diagnose"), 1),
]
labels = []
for (i, txt, sp, a, x, y, side, t0, t1, red) in LAB:
    labels.append({"id": i, "space": sp, "a": a, "x": x, "y": y, "w": 34 + len(txt) * 23, "side": side, "t0": round(t0, 3), "t1": round(t1, 3)})
P = {"ch": {k: [starts[k], round(starts[k] + VO[k]["slot"], 3)] for k in ORDER},
     "cue": {"meninges": gt("what", "meninges"), "dura": gt("layers", "dura"), "arachnoid": gt("layers", "arachnoid"),
             "csf": gt("layers", "cerebrospinal"), "germs": gt("infect", "germs"), "swell": gt("infect", "swell"),
             "viruses": gt("cause", "viruses"), "bacteria": gt("cause", "bacteria"), "needle": gt("diagnose", "needle"),
             "fluid": gt("diagnose", "fluid")},
     "labels": labels}
pills = "\n".join(f'    <div class="lb{" red" if red else ""}" id="{i}" style="left:{x}px;top:{y}px">{txt}</div>' for (i, txt, sp, a, x, y, side, t0, t1, red) in LAB)
lines = "\n".join(f'      <line id="{L[0]}-ln" x1="0" y1="0" x2="0" y2="0" stroke="{"#b3202f" if L[-1] else "#1d4b51"}" stroke-width="3" style="opacity:0"/>'
                  f'<circle id="{L[0]}-dt" cx="0" cy="0" r="9" fill="#fff" stroke="{"#b3202f" if L[-1] else "#1d4b51"}" stroke-width="4" style="opacity:0"/>' for L in LAB)
stage = f"""<template>
  <style>
#root {{ position:absolute; inset:0; overflow:hidden; }}
#st-canvas {{ position:absolute; left:0; top:0; width:{W}px; height:{H}px; }}
#st-svg {{ position:absolute; left:0; top:0; }}
.lb {{ position:absolute; font:800 32px/1 'Montserrat'; color:#1d4b51; background:#fff; padding:12px 17px; border-radius:14px;
  border-left:6px solid #007e8a; box-shadow:0 4px 14px rgba(0,0,0,.10); opacity:0; white-space:nowrap; }}
.lb.red {{ color:#b3202f; border-left-color:#d62839; }}
  </style>
  <div id="root" data-composition-id="stage" data-width="{W}" data-height="{H}" data-layout-allow-overlap data-layout-allow-occlusion>
    <canvas id="st-canvas" width="{W}" height="{H}"></canvas>
    <svg id="st-svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" data-layout-ignore>
{lines}
    </svg>
{pills}
  </div>
  <script>
    const P = {json.dumps(P)};
{open("tools/stage3d.js", encoding="utf-8").read()}
    const tl = gsap.timeline({{ paused: true }});
    tl.set({{}}, {{}}, {TOTAL});
    window.__timelines["stage"] = tl;
  </script>
</template>
"""

# ---------- captions ----------
groups = []
for k in ORDER:
    toks, ws = VO[k]["text"].split(), VO[k]["words"]
    assert len(toks) == len(ws), (k, len(toks), len(ws))
    cur = []
    for tok, w in zip(toks, ws):
        cur.append((tok, w))
        if len(cur) == 4 or re.search(r"[.?!,:]$", tok) or w is ws[-1]:
            groups.append((k, cur)); cur = []
cap_html, cap_js = [], []
for gi, (k, ws) in enumerate(groups):
    off = starts[k] + LEAD
    s = round(off + ws[0][1]["s"] - 0.08, 3)
    nxt = groups[gi + 1] if gi + 1 < len(groups) else None
    e = round(off + ws[-1][1]["e"] + 0.25, 3)
    if nxt and nxt[0] == k:
        e = round(min(e, starts[k] + LEAD + nxt[1][0][1]["s"] - 0.08), 3)
    spans = " ".join(f'<span id="cw{gi}-{j}">{tok.rstrip(",.:")}</span>' for j, (tok, _) in enumerate(ws))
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

badge = scene("badge", """
    <div id="bd-row"><img id="bd-logo" src="assets/img/logo.jpg" alt=""><span id="bd-name">GIFTED STUDENTS SCHOOL<br>BASRA</span></div>""", """
#bd-row { position:absolute; left:110px; right:110px; top:232px; display:flex; align-items:center; justify-content:center; }
#bd-logo { width:96px; height:96px; object-fit:contain; border-radius:50%; background:#fff; box-shadow:0 2px 10px rgba(0,0,0,.08); }
#bd-name { font:800 28px/1.2 'Montserrat', sans-serif; color:#487e84; margin-left:18px; letter-spacing:.03em; }
""", f"""    tl.fromTo('#bd-row', {{opacity:0}}, {{opacity:1, duration:.3}}, 0);
    tl.to('#bd-name', {{color:'#ffffff', duration:.25}}, {starts['act']});
    tl.to('#bd-name', {{color:'#487e84', duration:.01}}, {starts['end'] - .02});""")

# ---------- write ----------
os.makedirs("compositions", exist_ok=True)
for f in os.listdir("compositions"):
    if f.endswith(".html"): os.remove(os.path.join("compositions", f))
for k, html in scenes.items():
    open(f"compositions/{k}.html", "w", encoding="utf-8").write(html)
open("compositions/captions.html", "w", encoding="utf-8").write(captions)
open("compositions/stage.html", "w", encoding="utf-8").write(stage)
open("compositions/badge.html", "w", encoding="utf-8").write(badge)

hosts, audio = [], []
for k in ORDER + ["end"]:
    d = VO[k]["slot"] if k in VO else END
    hosts.append(f'      <div id="{k}" data-composition-id="{k}" data-composition-src="compositions/{k}.html" data-start="{starts[k]}" '
                 f'data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:3"></div>')
for k in ORDER:
    audio.append(f'      <audio id="vo-{k}" class="clip" src="assets/audio/vo_{k}.mp3" data-start="{round(starts[k]+LEAD,3)}" data-duration="{VO[k]["dur"]}" data-track-index="3" data-volume="1"></audio>')
for i, k in enumerate(ORDER[1:] + ["end"]):
    audio.append(f'      <audio id="sfx-{i}" class="clip" src="assets/audio/whoosh-short.mp3" data-start="{max(0, starts[k]-0.15):.3f}" data-duration="2.6" data-track-index="{5+i%2}" data-volume="0.3"></audio>')

index = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>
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
      <div id="stage" data-composition-id="stage" data-composition-src="compositions/stage.html" data-start="0" data-duration="{starts['end']}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:2"></div>
      <div id="badge" data-composition-id="badge" data-composition-src="compositions/badge.html" data-start="0" data-duration="{starts['end']}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:20"></div>
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{starts['end']}" data-track-index="4" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:30"></div>
{chr(10).join(audio)}
      <audio id="music" class="clip" src="assets/audio/track_long.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="7" data-volume="0.12" data-fade-in="0.5" data-fade-out="3"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(index)
print("total", TOTAL, "s;", len(groups), "caption groups")
print({k: starts[k] for k in starts})
