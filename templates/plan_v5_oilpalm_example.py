# EP13 oil palm - edit plan v5 (no chapter dots, top-right calc box, example-village intro). Based on v4 for engine_v3: footage + glass calculations, paper only for chapter cards, character portraits. Writes graphics/scenes.json + graphics/sfx.json
import json, os
EP = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(f"{EP}/timeline.json")); DUR = TL["duration"]
T = {l["id"]: l for l in TL["lines"]}
SC = {l["id"]: l for l in json.load(open(f"{EP}/script.json"))}
W = {}
for ch in json.load(open(f"{EP}/audio/words.json")):
    ws = [w for w in ch["words"] if w["text"].strip()]; k = 0
    for i in ch["ids"]:
        n = len(SC[i]["text"].split()); W[i] = ws[k:k + n]; k += n
def S(i): return T[i]["start"]
def E(i): return T[i]["end"]
def w(i, key=0):
    ws = W[i]
    if isinstance(key, int): return max(0, ws[key]["start"] - 0.12)
    for x in ws:
        if key in x["text"]: return max(0, x["start"] - 0.12)
    raise KeyError((i, key))
FR = f"{EP}/footage"
def vid(name, off=0, rate=1):
    d = f"{FR}/clips/{name}"; return dict(dir=d, fps=30, n=len(os.listdir(d)), off=off, rate=rate)
def ph(name): return f"{FR}/stills/{name}.jpg"
SCN = []; SFX = []
def sfx(t, name, gain=0): SFX.append(dict(t=round(t, 3), name=name, gain=gain))
def add(start, html="", **kw): SCN.append(dict(start=round(start, 3), html=html, **kw))
# ---------- html helpers ----------
def m(text, t, cls=""):  # masked line reveal
    return f'<span class="mw {cls}"><span data-mask="{t:.2f}">{text}</span></span>'
def cnt(to, t, dur=1.3, pre="₹", frm=0, dec=0, suf=""):
    return f'<span data-count="{frm},{to},{t:.2f},{dur},{dec}" data-pre="{pre}" data-suf="{suf}">{pre}{frm}{suf}</span>'
def roll(to, s0, cue, pre="₹", dec=0, suf=""):
    a = min(cue, s0 + .45); d = max(1.1, cue + .35 - a)
    return f'<span data-count="0,{to},{a:.2f},{d:.2f},{dec}" data-pre="{pre}" data-suf="{suf}">{pre}0{suf}</span>', a
def tag(n, name): return f'<div class="tag" data-in="{0:.2f}"><b>{n:02d}</b>{name}</div>'
def lt(t, kick=None, title=None, num=None, numsize=150, sub=None, src=None):
    h = '<div class="lt">'
    if kick: h += f'<div class="kick" data-in="{t:.2f}"><span class="bar" data-draw="{t:.2f},.6"></span>{kick}</div>'
    if title: h += f'<div class="ttl">{m(title, t + .15)}</div>'
    if num: h += f'<div class="num" style="font-size:{numsize}px;margin-top:14px" data-in="{num[1]:.2f}">{num[0]}</div>'
    if sub: h += f'<div class="kick" style="margin-top:18px" data-in="{sub[1]:.2f}">{sub[0]}</div>'
    h += '</div>'
    if src: h += f'<div class="src" data-in="{t + .4:.2f}">{src}</div>'
    return h
def paper(inner, center=False, src=None, t=0):
    h = f'<div class="c{" cc" if center else ""}">{inner}</div>'
    if src: h += f'<div class="src" data-in="{t + .5:.2f}">{src}</div>'
    return h
def k2(text, t): return f'<div class="k2" data-in="{t:.2f}"><span class="bar" data-draw="{t:.2f},.6"></span>{text}</div>'
def chapter(i, n, title):
    t = S(i) - 0.9 if i != "cl01" else S(i) - 0.9
    t = max(t, SCN[-1]["start"] + 1.0)
    dots = "".join(f'<i class="{"cur" if k == n else ("on" if k < n else "")}"></i>' for k in range(1, 9))
    add(t, paper(f'<div class="chap" style="display:flex;flex-direction:column;align-items:center"><div class="idx" data-in="{t + .1:.2f}">అధ్యాయం {n:02d} / 08</div><div class="t">{m(title, t + .25)}</div></div>', center=True), cls="paper chapcard", xf=.4)
    sfx(t, "whoosh", -4)
CUR = {"ch": 0, "name": ""}
def foot(t, src, html="", move="in", full=False, low=True, xf=.3):
    kw = dict(move=move, full=full, low=low, xf=xf)
    if isinstance(src, dict): kw["video"] = src
    else: kw["photo"] = src
    LAST.update(src=src, t=t)
    tg = f'<div class="tag" data-in="{t + .2:.2f}"><b>{CUR["ch"]:02d}</b>{CUR["name"]}</div>' if CUR["ch"] else ""
    add(t, tg + html, **kw)
LAST = {"src": None, "t": 0}
def bgsrc(t, bg=None):
    src = bg if bg is not None else LAST["src"]
    if isinstance(src, dict):
        v = dict(src); v["off"] = v["off"] + (t - LAST["t"]) * v["rate"] if bg is None else v["off"]
        if v["off"] > v["n"] / 30 - 4: v["off"] = 0
        return {"video": v}
    return {"photo": src}
def pap(t, inner, center=False, src=None, xf=.35, bg=None):  # calculation over blurred, dimmed footage
    add(t, paper(inner, center, src, t), cls="glass", xf=xf, full=True, low=False, move="none", **bgsrc(t, bg))
def card(t, inner, center=False, xf=.35):  # rare white paper moment
    add(t, paper(inner, center, None, t), cls="paper", xf=xf)
CH = f"{FR}/chars"
def pf(name, size=220, rnd=False, extra=""):
    return f'<span class="pf{" r" if rnd else ""}" style="width:{size}px;height:{size}px;background-image:url({CH}/{name}.png);{extra}"></span>'
def ltc(t, char, kick, title, size=230, sub=None):  # lower third with character portrait
    h = f'<div class="lt"><div class="whoc"><div data-sx="{t:.2f}">{pf(char, size)}</div><div>'
    if kick: h += f'<div class="kick" data-in="{t + .2:.2f}"><span class="bar" data-draw="{t + .2:.2f},.6"></span>{kick}</div>'
    h += f'<div class="ttl">{m(title, t + .35)}</div>'
    if sub: h += f'<div class="kick" style="margin-top:14px" data-in="{sub[1]:.2f}">{sub[0]}</div>'
    return h + '</div></div></div>'
def sub_dock(t):  # reusable subscribe template (no subscriber count)
    sfx(t + 1.55, "click", -2); sfx(t + 2.0, "bell", -8)
    cursor = (f'<svg class="cur" viewBox="0 0 24 24" style="left:0;top:0" data-move="{t + .6:.2f},{t + 1.45:.2f},1180,980,1150,905" data-press="{t + 1.5:.2f}" data-in="{t + .5:.2f}" data-out="{t + 3.3:.2f}">'
              '<path d="M5 2l14 11-6.2.9 3.6 7.3-2.6 1.3-3.6-7.4L5 20z" fill="#fff" stroke="#111" stroke-width="1.3"/></svg>')
    return (f'<div class="dock"><div class="yt" data-sx="{t:.2f}" data-out="{t + 4.6:.2f}"><div class="av" style="background-image:url(LOGO)"></div><div class="nm">Income Explains</div>'
            f'<div class="bt" data-cls="{t + 1.55:.2f}:on" data-press="{t + 1.5:.2f}"><span class="s1">Subscribe</span><span class="s2">Subscribed</span></div>'
            f'<div class="bell" data-in="{t + 2.0:.2f}"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M12 22a2.5 2.5 0 0 0 2.4-2h-4.8A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.8V3a1.5 1.5 0 0 0-3 0v1.2A7 7 0 0 0 5 11v5l-2 2v1h18v-1z" fill="#fff"/></svg></div></div></div>') + cursor
def like_dock(t):
    sfx(t + 1.25, "click", -2)
    thumb = '<svg width="44" height="44" viewBox="0 0 24 24"><path d="M2 21h4V9H2v12zm20-11a2 2 0 0 0-2-2h-6.3l1-4.6v-.3c0-.4-.2-.8-.4-1.1L13.2 1 6.6 7.6c-.4.4-.6.9-.6 1.4V19a2 2 0 0 0 2 2h9c.8 0 1.5-.5 1.8-1.2l3-7.1c.1-.2.2-.5.2-.7z" fill="{c}"/></svg>'
    share = '<svg width="40" height="40" viewBox="0 0 24 24"><path d="M14 4v4C7 9 4 14 3 19c2.5-3.5 6-5.1 11-5.1V18l7-7-7-7z" fill="#fff"/></svg>'
    cursor = (f'<svg class="cur" viewBox="0 0 24 24" style="left:0;top:0" data-move="{t + .5:.2f},{t + 1.2:.2f},1000,1000,850,905" data-press="{t + 1.2:.2f}" data-in="{t + .4:.2f}" data-out="{t + 3.0:.2f}">'
              '<path d="M5 2l14 11-6.2.9 3.6 7.3-2.6 1.3-3.6-7.4L5 20z" fill="#fff" stroke="#111" stroke-width="1.3"/></svg>')
    return (f'<div class="dock"><div class="like" data-sx="{t:.2f}" data-out="{t + 4.4:.2f}"><div data-press="{t + 1.2:.2f}">'
            f'<span style="position:relative;width:44px;height:44px;display:inline-block">'
            f'<span style="position:absolute;inset:0">{thumb.format(c="#fff")}</span>'
            f'<span style="position:absolute;inset:0" data-in="{t + 1.25:.2f}">{thumb.format(c="#d9480f")}</span></span>'
            f'<span>Like</span></div><div class="sep"></div><div>{share}<span>Share</span></div></div></div>') + cursor
T0 = [0]
def vbars(items, maxv, unit="₹", h=380, hl=None):
    # bars that grow upward: uses scaleY via wrapper rotate trick (data-draw is scaleX), so rotate -90.
    out = '<div style="display:flex;align-items:flex-end;gap:80px;margin-top:40px;border-bottom:2px solid var(--ink);padding:0 30px">'
    for j, (lab, v, t, suf) in enumerate(items):
        c = "var(--acc)" if hl == j else "var(--ink)"
        hh = max(8, int(h * v / maxv))
        out += (f'<div style="display:flex;flex-direction:column;align-items:center;width:210px">'
                f'<div class="num" style="font-size:54px;margin-bottom:18px;color:{c}" data-in="{t + .25:.2f}">{cnt(v, t + .25, 1.0, unit, suf=suf)}</div>'
                f'<div style="width:150px;height:{hh}px;background:{c};border-radius:12px 12px 4px 4px;transform-origin:bottom" data-grow="{t:.2f},.9"></div>'
                f'<div style="font-size:36px;font-weight:600;color:var(--ink2);margin-top:20px" data-in="{min(t, T0[0] + .5 + .15 * j):.2f}">{lab}</div></div>')
    return out + '</div>'

# ================= HOOK =================
t = 0
foot(0, vid("aerial", 0, .8), lt(w("ho01", "ఎకరాకి"), "ఊర్లో వినిపించే మాట", None, (cnt(200000, w("ho01", "రెండు"), 1.4), w("ho01", "రెండు")), 170, ("ఎకరాకి · ఏడాదికి", w("ho01", "రెండు") + .6)), move="none")
foot(S("ho02") - .1, vid("cash", 0, .9), lt(S("ho02"), "మా పని", "ప్రతి రూపాయి లెక్క"), move="in")
t = S("ho03") - .1
pap(t, k2("4వ ఏడాది", t + .1) + f'<div class="h2" style="margin-top:14px">{m("రైతు చేతికి నెలకి", t + .3)}</div>' + (lambda c: f'<div class="hero acc" style="margin-top:26px" data-in="{c[1]:.2f}">{c[0]}</div>')(roll(5367, t, w("ho03", "ఐదు"))))
foot(S("ho04") - .1, vid("twofields", 0, .9), lt(S("ho04") + .1, "పక్క పొలం · వరి", "దాదాపు అంతే"))
foot(S("ho05") - .1, vid("sunset", 0), lt(S("ho05") + .1, None, "నాలుగేళ్లు ఎందుకు ఎదురుచూడాలి?"), move="out")
pap(S("ho06") - .1, f'<div class="h" style="max-width:1500px">{m("ఆ ₹2 లక్షల వెనక", S("ho06"))}{m("<span class=acc>అసలు కథ</span>", S("ho06") + .25)}</div>', center=True)
sfx(S("ho06"), "swish", -6)
# ================= INTRO =================
CUR.update(ch=0)
foot(S("in01") - .1, ph("village"), lt(S("in01") + .2, "మా ఉదాహరణ", "ఆయిల్ పామ్ పండే ఒక పల్లె"), move="r")
foot(S("in02") - .1, vid("planting", 0, .55), ltc(w("in02", "రాములుది"), "ramulu", "2022 · ఆయిల్ పామ్ వేశాడు", "రాములు"))
foot(S("in03") - .1, ph("paddy_sunset"), ltc(w("in03", "సత్తయ్యది"), "sattayya", "పక్క పొలం · ఏడాదికి 2 వరి పంటలు", "సత్తయ్య"), move="l")
pap(S("in04") - .1, f'<div data-sx="{S("in04"):.2f}">{pf("sattayya", 190, True)}</div><div class="sm" style="margin-top:22px" data-in="{S("in04") + .2:.2f}">మొక్కలు నాటిన రోజు, సత్తయ్య నవ్వాడు</div><div class="h" style="margin-top:10px;max-width:1400px"><span class="acc" style="font-family:Inter Tight;font-size:140px;line-height:0;vertical-align:-40px" data-in="{S("in04") + .6:.2f}">“</span>{m("అప్పటిదాకా", S("in04") + .8)}{m("ఏం తింటావ్?", S("in04") + 1.0)}</div>', center=True)
foot(S("in06") - .1, ph("img1"), ltc(w("in06", "లక్ష్మి"), "lakshmi", "ఆ రాత్రి · రాములు భార్య", "లక్ష్మి కూడా అదే అడిగింది"), move="in")
t = S("in07") - .1
dots = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:18px" data-in="{t + .3 + .25 * k:.2f}"><i style="width:22px;height:22px;border-radius:50%;background:{"var(--acc)" if k == 4 else "var(--ink)"};display:block"></i><span class="num" style="font-size:44px;color:{"var(--acc)" if k == 4 else "var(--ink)"}">{2022 + k}</span></div>' for k in range(5))
pap(t, f'<div style="position:relative;width:1400px"><div class="line" style="position:absolute;left:11px;right:11px;top:10px;background:var(--ink);opacity:.25" data-draw="{t + .2:.2f},1.4"></div><div style="display:flex;justify-content:space-between">{dots}</div></div><div style="display:flex;align-items:center;gap:36px;margin-top:70px"><span data-sx="{w("in07", "ఇద్దరి"):.2f}">{pf("ramulu", 150, True)}</span><span data-sx="{w("in07", "ఇద్దరి") + .15:.2f}">{pf("sattayya", 150, True)}</span><div class="h2" style="margin-left:14px">{m("ఇద్దరి లెక్కా మన ముందు", w("in07", "ఇద్దరి") + .2)}</div></div>', center=True)
t = S("in08") - .1
ts_ = w("in09", "సబ్") - .9
foot(t, ph("nursery"), f'<div data-out="{ts_ - .3:.2f}">' + lt(t + .2, "ప్రతి వారం", "ఒక పల్లె పంట · ప్రతి రూపాయి లెక్క") + '</div>' + sub_dock(ts_), move="in")
foot(S("in10") - .1, vid("aerial", 5, .8), lt(S("in10") + .1, "మోడల్ రైతులు", "అంకెలు నిజమైన ధరల నుంచి"), move="none")
# ================= CLARITY =================
chapter("cl01", 1, "ముందు ఒక్క మాట"); CUR.update(ch=1, name="ముందు ఒక్క మాట")
t = S("cl02") - .1
foot(t, ph("oil_jugs"), f'<div class="lt"><div class="kick" data-in="{t + .2:.2f}"><span class="bar" data-draw="{t + .2:.2f},.6"></span>ప్రభుత్వ ధర</div><div class="ttl"><span class="mw"><span data-mask="{w("cl02", "నూనె"):.2f}" style="position:relative">నూనె ధర<i data-draw="{w("cl02", "కాదు"):.2f},.5" style="position:absolute;left:-2%;top:55%;width:104%;height:6px;background:var(--acc);border-radius:3px;transform-origin:left"></i></span></span> {m("కాదు", w("cl02", "కాదు"))}</div></div>')
t = S("cl03") - .1
foot(t, ph("ffb_pile"), lt(t + .2, "కోసిన గెలల ధర · టన్నుకి", None, (cnt(22658, w("cl03", "ఇరవై"), 1.4), w("cl03", "ఇరవై")), 160, src="SOURCE · TELANGANA OIL PALM MISSION · DEC 2026"), move="in")
t = S("cl04") - .1
pap(t, f'<div class="eq" style="font-size:56px;color:var(--ink2)" data-in="{t + .1:.2f}">₹22,658 <span class="op">÷</span> 1,000 <span class="te" style="font-size:44px">కిలోలు</span></div><div class="rule" style="width:640px;margin:40px 0" data-draw="{t + .5:.2f},.7"></div><div class="hero" data-in="{t + .4:.2f}">≈ {roll(23, t, w("cl04", "ఇరవై"))[0]}</div><div class="h2" style="margin-top:16px">{m("ఒక కిలో గెలకి", w("cl04", "ఇరవై") + .4)}</div>', center=True)
foot(S("cl05") - .1, vid("weigh", 0, .9), lt(S("cl05") + .1, "ప్రతి నెలా మారే ధర", "ప్రభుత్వం నిర్ణయిస్తుంది"))
t = S("cl06") - .1
pap(t, k2("రెండో మాట", t + .1) + f'<div class="h" style="margin-top:26px">{m("నెలకి ఆదాయం", w("cl06", "నెలకి"))}{m("<span class=mute>≠</span> జీతం", w("cl06", "జీతం"))}</div>'
    + f'<div class="eq" style="font-size:64px;margin-top:60px" data-in="{S("cl07"):.2f}"><span class="te">ఏడాది లాభం</span><span class="op">÷</span><span class="acc">12</span></div>')
# ================= INVEST =================
chapter("iv01", 2, "పెట్టుబడి"); CUR.update(ch=2, name="పెట్టుబడి")
t = S("iv02") - .1
grid = ""
import math
k = 0
for r in range(7):
    for c in range(9 if r % 2 == 0 else 8):
        if k >= 57: break
        x = c * 66 + (33 if r % 2 else 0); y = r * 58
        grid += f'<i style="position:absolute;left:{x}px;top:{y}px;width:20px;height:20px;border-radius:50%;background:var(--green)" data-in="{t + .3 + k * .025:.2f}"></i>'; k += 1
pap(t, f'<div style="display:flex;align-items:center;gap:140px"><div style="position:relative;width:560px;height:370px">{grid}</div><div><div class="hero" data-in="{w("iv02", "యాభై"):.2f}">{cnt(57, w("iv02", "యాభై"), 1.2, "")}</div><div class="h2">{m("మొక్కలు · 1 ఎకరం", w("iv02", "మొక్కలు"))}</div><div class="sm" style="margin-top:22px" data-in="{w("iv02", "తొమ్మిది"):.2f}">చెట్టుకి చెట్టుకి 9 మీటర్లు</div></div></div>')
t = S("iv03") - .1
foot(t, ph("nursery"), f'<div class="lt"><div class="kick" data-in="{t + .2:.2f}"><span class="bar" data-draw="{t + .2:.2f},.6"></span>ఒక్కో మొక్క</div><div style="display:flex;align-items:baseline;gap:50px;margin-top:16px"><span class="num" style="font-size:120px;position:relative;color:rgba(255,255,255,.7)" data-in="{w("iv03", "నూట"):.2f}">₹193<i data-draw="{w("iv03", "కానీ"):.2f},.5" style="position:absolute;left:-3%;top:50%;width:106%;height:7px;background:var(--acc);border-radius:4px;transform-origin:left"></i></span><span class="num" style="font-size:170px" data-in="{w("iv03", "ఇరవై"):.2f}">₹20</span></div><div class="kick" style="margin-top:16px" data-in="{w("iv03", "ఇరవై") + .5:.2f}">రాములు కట్టింది</div></div>', move="out")
t = S("iv04") - .1
pap(t, f'<div class="eq" style="font-size:60px;color:var(--ink2)" data-in="{t + .1:.2f}">57 <span class="op">×</span> ₹20</div><div class="hero" style="margin-top:24px" data-in="{roll(1140, t, w("iv04", "వెయ్యి"))[1]:.2f}">{roll(1140, t, w("iv04", "వెయ్యి"))[0]}</div><div class="h2" style="margin-top:14px">{m("మొక్కల ఖర్చు · రాములుకి", w("iv04", "వెయ్యి") + .3)}</div>', center=True)
t = S("iv05") - .1
foot(t, ph("drip_palm"), lt(t + .2, "సబ్సిడీ", "డ్రిప్ 80–100%", (f'₹4,200 <span class="te" style="font-size:64px;font-weight:500;opacity:.8">× 4 ఏళ్లు</span>', w("iv05", "ఎరువులకి")), 120), move="in")
t = S("iv06") - .1
pap(t, k2("ఎకరానికి ప్రభుత్వ సాయం", t + .1) + (lambda c: f'<div class="hero grn" style="margin-top:20px" data-in="{c[1]:.2f}">{c[0]}</div>')(roll(50918, t, w("iv06", "యాభై"))), src="SOURCE · SURYAPET DISTRICT HORTICULTURE · NMEO-OP")
t = S("iv07") - .1
foot(t, vid("fert", 0, .7), lt(t + .2, "రాములు సొంత ఖర్చు · 1వ ఏడాది", None, (cnt(26618, w("iv07", "ఇరవై"), 1.3), w("iv07", "ఇరవై")), 150, ("గుంతలు · నాటడం · ఎరువు · కూలీ  <span style='opacity:.6'>· అంచనా</span>", w("iv07", "ఇరవై") + .6)))
t = S("iv08") - .1
pap(t, f'<div class="h" style="font-size:110px"><span class="mw"><span data-mask="{w("iv08", "డబ్బు"):.2f}" style="position:relative;color:var(--ink3)">డబ్బు<i data-draw="{w("iv08", "కాదు"):.2f},.45" style="position:absolute;left:-3%;top:52%;width:106%;height:7px;background:var(--ink3);border-radius:4px;transform-origin:left"></i></span></span></div><div class="h acc" style="font-size:170px;margin-top:10px">{m("సమయం", w("iv08", "సమయం"))}</div>', center=True)
sfx(w("iv08", "సమయం"), "hit", -12)
# ================= WAIT =================
chapter("wa01", 3, "ఎదురుచూపు"); CUR.update(ch=3, name="ఎదురుచూపు")
t = S("wa02") - .1
yrs = "".join(f'<div style="text-align:center" data-in="{t + .4 + .3 * k:.2f}"><div class="te" style="font-size:40px;color:var(--ink3);font-weight:600">{k}వ ఏడాది</div><div class="num" style="font-size:96px;margin-top:10px">₹0</div></div>' for k in (1, 2, 3))
pap(t, k2("మొదటి మూడేళ్లు · గెల రాదు", t + .1) + f'<div style="display:flex;gap:160px;margin-top:70px">{yrs}</div>')
foot(S("wa03") - .1, vid("fert", 5, .9), lt(S("wa03") + .1, "ప్రతి రోజు పని", "నీళ్లు · ఎరువు · కలుపు"))
foot(S("wa04") - .1, ph("img1"), ltc(w("wa04", "నాలుగేళ్లు"), "lakshmi", "లక్ష్మి ప్రశ్న", "“నాలుగేళ్లు ఏం తింటాం?”"), move="out")
t = S("wa05") - .1
foot(t, vid("intercrop", 0, .75), ltc(w("wa05", "ఖాళీ"), "ramulu", "రాములు జవాబు", "చెట్ల మధ్య ఖాళీ నేల", sub=("మొక్కజొన్న · వేరుశనగ · కూరగాయలు", w("wa06", "మొక్కజొన్న"))), move="in")
t = S("wa07") - .1
T0[0] = t; pap(t, k2("అంతర పంటతో మిగిలింది <span class='est'>అంచనా</span>", t + .1) + vbars([("1వ ఏడాది", 15000, w("wa07", "పదిహేను"), ""), ("2వ ఏడాది", 12000, w("wa07", "పన్నెండు"), ""), ("3వ ఏడాది", 5000, w("wa08", "ఐదు"), "")], 15000, h=330, hl=2))
foot(S("wa09") - .1, ph("paddy_evening"), ltc(S("wa09") + .1, "sattayya", "పక్క పొలం · వరి", "సత్తయ్య లెక్క"), move="r")
t = S("wa10") - .1
pap(t, f'<div style="display:flex;align-items:center;gap:26px" data-in="{t + .1:.2f}">{pf("sattayya", 110, True)}<span class="h2" style="font-size:52px">సత్తయ్య · ఒక వరి పంట</span></div>' +
    f'<div class="eq" style="font-size:66px;margin-top:40px" data-in="{w("wa10", "ఇరవై"):.2f}">24 <span class="te" style="font-size:46px;color:var(--ink2)">క్వింటాళ్లు</span> <span class="op">×</span> <span>₹2,941</span></div>'
    f'<div class="eq" style="font-size:66px;margin-top:26px;color:var(--red)" data-in="{w("wa11", "నలభై"):.2f}"><span class="op">−</span> ₹40,000 <span class="te" style="font-size:46px">ఖర్చు</span></div>'
    f'<div class="rule" style="width:900px;margin:36px 0" data-draw="{w("wa11", "ఒక"):.2f},.6"></div>'
    f'<div style="display:flex;gap:120px;align-items:baseline"><div data-in="{w("wa11", "ఒక"):.2f}"><div class="mid">₹30,584</div><div class="sm">ఒక పంటకి</div></div><div data-in="{w("wa11", "రెండు"):.2f}"><div class="mid grn">{cnt(61168, w("wa11", "రెండు") + .2, 1.2)}</div><div class="sm">ఏడాదికి · 2 పంటలు</div></div></div>',
    src="MSP ₹2,441 + ₹500 BONUS · 2026-27 · ఖర్చు అంచనా", )
t = S("wa12") - .1
pap(t, k2("మూడేళ్ల తర్వాత", t + .1) + f'<div class="duo" style="margin-top:50px"><div class="card" data-sx="{t + .3:.2f}"><div style="display:flex;align-items:center;gap:24px">{pf("sattayya", 120, True)}<div class="who">సత్తయ్య</div></div><div class="what">వరి</div><div class="val grn" data-in="{w("wa13", "ఒక") - .1:.2f}">{cnt(183504, w("wa13", "ఒక"), 1.4)}</div></div>'
    f'<div class="card" data-sx="{t + .45:.2f}"><div style="display:flex;align-items:center;gap:24px">{pf("ramulu", 120, True)}<div class="who">రాములు</div></div><div class="what">ఆయిల్ పామ్</div><div class="val red" data-in="{w("wa14", "ఇరవై") - .1:.2f}">{cnt(21606, w("wa14", "ఇరవై"), 1.2, "−₹")}</div></div></div>'
    f'<div style="margin-top:60px;display:flex;align-items:baseline;gap:30px" data-in="{w("wa15", "రెండు"):.2f}"><span class="h2">తేడా</span><span class="mid acc">{cnt(205110, w("wa15", "రెండు"), 1.4)}</span></div>')
sfx(w("wa15", "రెండు"), "hit", -12)
foot(S("wa16") - .1, vid("cash", 5, .8), lt(w("wa16", "రెండు"), None, "ఊర్లో చెప్పే ₹2 లక్షలు ఇదేనా?"), move="in")
# ================= HARVEST =================
chapter("ha01", 4, "మొదటి కోత"); CUR.update(ch=4, name="మొదటి కోత")
foot(S("ha01") + 1.4, vid("pole", 0, 1), lt(S("ha01") + 1.6, "4వ ఏడాది · తెల్లవారుజామున", "మొదటి గెల"), move="none")
foot(S("ha02") - .1, vid("bunchfall", 0, .6), lt(S("ha02") + .2, "చిన్న గెలలు", "ఒక్కోటి 5–6 కిలోలు"), move="none")
sfx(S("ha02") + .4, "hit", -14)
foot(S("ha03") - .1, vid("loading", 0, .9), lt(S("ha03") + .1, "ప్రతి 15 రోజులకి", "ఒక కోత"))
t = S("ha04") - .1
foot(t, ph("img2"), lt(w("ha04", "నాలుగు"), "ఏడాది మొత్తం", None, (cnt(4, w("ha04", "నాలుగు"), .8, "") + '<span class="te" style="font-size:96px;font-weight:600"> టన్నులు</span>', w("ha04", "నాలుగు")), 150), move="l")
t = S("ha05") - .1
pap(t, f'<div class="eq" style="font-size:66px;color:var(--ink2)" data-in="{t + .1:.2f}">4 <span class="te" style="font-size:46px">టన్నులు</span> <span class="op">×</span> ₹22,658</div><div class="rule" style="width:700px;margin:40px 0" data-draw="{t + .5:.2f},.7"></div><div class="hero" data-in="{t + .45:.2f}">{roll(90632, t, w("ha05", "తొంభై"))[0]}</div><div class="h2" style="margin-top:10px">{m("అమ్మకం", w("ha05", "అమ్మకం"))}</div>', center=True)
sfx(w("ha05", "తొంభై") + 1.2, "ding", -10)
# ledger: split layout, panel persists across footage changes
rows = [("అమ్మకం", "₹90,632", "", "ha06", 0), ("ఎరువులు", "− ₹8,633", "red", "ha07", "ఎనిమిది"), ("కూలీ", "− ₹12,000", "red", "ha08", "పన్నెండు"),
        ("కోత · రవాణా", "− ₹6,800", "red", "ha09", "పదిహేడు"), ("డ్రిప్ · ఇతర", "− ₹3,000", "red", "ha09", "మూడు"), ("ప్రభుత్వ సాయం", "+ ₹4,200", "grn", "ha10", "నాలుగు")]
def ledger(upto, tnew):
    h = '<div class="calc"><div class="hd">4వ ఏడాది లెక్క · ఎకరం</div><div style="margin-top:8px">'
    for j, (lab, val, c, i, key) in enumerate(rows[:upto]):
        tt = w(i, key) if j == upto - 1 and tnew else None
        a = f' data-in="{tt:.2f}"' if tt else ""
        h += f'<div class="rw"{a}><span class="lb">{lab}</span><span class="vl {c}">{val}</span></div>'
    return h + '</div></div>'
def ledfoot(t, src, upto, move="in"):
    kw = dict(move=move, low=False, xf=.3, cls="gv")
    if isinstance(src, dict): kw["video"] = src
    else: kw["photo"] = src
    add(t, ledger(upto, True), **kw)
    SCN[-1]["split"] = True
ledfoot(S("ha06") - .1, vid("weigh", 4, .8), 1)
ledfoot(S("ha07") - .1, vid("fert", 2, .8), 2)
ledfoot(S("ha08") - .1, ph("drip_line"), 3)
ledfoot(S("ha09") - .1, vid("loading", 5, .9), 4)
ledfoot(w("ha09", "డ్రిప్") - .1, ph("drip_palm"), 5)
ledfoot(S("ha10") - .1, ph("ffb_tree"), 6, move="out")
t = S("ha11") - .1
pap(t, f'<div style="display:flex;align-items:center;gap:26px" data-in="{t + .1:.2f}">{pf("ramulu", 110, True)}<span class="h2" style="font-size:52px">4వ ఏడాది · రాములు లాభం</span></div>' + f'<div class="hero" style="margin-top:20px" data-in="{t + .45:.2f}">{roll(64399, t, w("ha11", "అరవై"))[0]}</div>'
    f'<div style="display:flex;align-items:baseline;gap:26px;margin-top:40px" data-in="{w("ha11", "నెలకి"):.2f}"><span class="h2">నెలకి</span><span class="mid acc">{cnt(5367, w("ha11", "ఐదు"), 1.2)}</span></div>')
sfx(w("ha11", "అరవై") + 1.2, "ding", -10)
t = S("ha12") - .1
pap(t, k2("4వ ఏడాది · నెలకి", t + .1) + f'<div class="duo" style="margin-top:50px"><div class="card" data-sx="{t + .2:.2f}"><div style="display:flex;align-items:center;gap:24px">{pf("ramulu", 120, True)}<div class="who">రాములు</div></div><div class="what">ఆయిల్ పామ్</div><div class="val acc">₹5,367</div></div>'
    f'<div class="card" data-sx="{t + .45:.2f}"><div style="display:flex;align-items:center;gap:24px">{pf("sattayya", 120, True)}<div class="who">సత్తయ్య</div></div><div class="what">వరి</div><div class="val" data-in="{w("ha12", "ఐదు") - .1:.2f}">{cnt(5097, w("ha12", "ఐదు"), 1.2)}</div></div></div>'
    f'<div class="h" style="margin-top:60px;font-size:80px">{m("≈ దాదాపు సమానం", w("ha13", "దాదాపు"))}</div>')
t = S("ha14") - .1
foot(t, vid("twofields", 4.5, .8), f'<div class="lt"><div class="ttl">{m("మీరైతే ఏం చేసేవారు?", t + .2)}</div><div style="display:flex;gap:26px;margin-top:34px"><div data-sx="{w("ha14", "ఒకటి"):.2f}" style="background:rgba(250,248,243,.95);color:var(--ink);border-radius:20px;padding:22px 40px 14px;font-size:48px;font-weight:700"><span class="num acc" style="font-size:52px">1</span>&nbsp; ఆయిల్ పామ్</div><div data-sx="{w("ha14", "రెండు"):.2f}" style="background:rgba(250,248,243,.95);color:var(--ink);border-radius:20px;padding:22px 40px 14px;font-size:48px;font-weight:700"><span class="num grn" style="font-size:52px">2</span>&nbsp; వరి</div></div><div class="kick" style="margin-top:28px" data-in="{w("ha14", "కామెంట్"):.2f}">కామెంట్‌లో చెప్పండి</div></div>')
sfx(w("ha14", "ఒకటి"), "swish", -8); sfx(w("ha14", "రెండు"), "swish", -8)
# ================= LATER =================
chapter("la01", 5, "అసలు కథ"); CUR.update(ch=5, name="అసలు కథ")
foot(S("la02") - .1, vid("aerial", 4, .7), lt(S("la02") + .2, "ఏడాదికేడాది", "చెట్టుతో పాటు కోత పెరుగుతుంది"), move="none")
t = S("la03") - .1
T0[0] = t; pap(t, k2("ఎకరానికి గెలలు <span class='est'>అంచనా</span>", t + .1) + vbars([("4వ ఏడాది", 4, t + .4, " t"), ("5వ ఏడాది", 6, w("la03", "ఆరు"), " t"), ("6వ ఏడాది", 8, w("la03", "ఎనిమిది"), " t"), ("7వ ఏడాది", 10, w("la03", "పది"), " t")], 10, unit="", h=330, hl=3))
t = S("la04") - .1
foot(t, ph("ffb_tree"), lt(t + .2, "7వ ఏడాది · 10 టన్నులు · అమ్మకం", None, (cnt(226580, w("la04", "రెండు"), 1.4), w("la04", "రెండు")), 160), move="in")
t = S("la05") - .1
pap(t, f'<div class="sm" data-in="{t + .1:.2f}">ఊర్లో చెప్పే ₹2 లక్షలు ఇదే</div><div style="display:flex;align-items:baseline;gap:50px;margin-top:30px"><span class="mid te" style="font-weight:700" data-in="{w("la05", "అమ్మకం"):.2f}">అమ్మకం</span><span class="mid mute" data-in="{w("la05", "లాభం"):.2f}">≠</span><span class="mid acc te" style="font-weight:700" data-in="{w("la05", "లాభం"):.2f}">లాభం</span></div><div class="h2" style="margin-top:40px">{m("అది కూడా 7వ ఏడాది నుంచి", w("la05", "కూడా"))}</div>', center=True)
t = S("la06") - .1
foot(t, vid("sunset", 0, .9), lt(w("la06", "చేతికి"), "ఖర్చులు ₹40,000 పోను · 7వ ఏడాది", None, (cnt(185947, w("la06", "ఒక"), 1.4), w("la06", "ఒక")), 150, (f'నెలకి <b class="num" style="font-size:50px">₹15,496</b>', w("la06", "నెలకి"))), move="in")
# crossover chart (cumulative)
mj = json.load(open(f"{EP}/model.json"))["rows"]
t = S("la07") - .1
X0, Y0, Wd, Hd = 140, 40, 1300, 520
lo, hi = -100000, 1100000
def px(y): return X0 + (y - 1) * Wd / 9
def py(v): return Y0 + Hd - (v - lo) * Hd / (hi - lo)
pr = " ".join(f'{"M" if r["year"] == 1 else "L"}{px(r["year"]):.0f},{py(r["cum_op"]):.0f}' for r in mj)
pp = " ".join(f'{"M" if r["year"] == 1 else "L"}{px(r["year"]):.0f},{py(r["cum_paddy"]):.0f}' for r in mj)
grid = "".join(f'<line x1="{X0}" x2="{X0 + Wd}" y1="{py(v):.0f}" y2="{py(v):.0f}" stroke="rgba(255,255,255,.12)" stroke-width="2"/><text x="{X0 - 24}" y="{py(v) + 10:.0f}" text-anchor="end" font-size="30" fill="rgba(255,255,255,.55)">{"₹" + str(v // 100000) + "L" if v else "0"}</text>' for v in (0, 200000, 400000, 600000, 800000, 1000000))
xl = "".join(f'<text x="{px(y):.0f}" y="{Y0 + Hd + 50}" text-anchor="middle" font-size="32" fill="{"#ff8a4c" if y == 7 else "rgba(255,255,255,.55)"}" font-weight="{700 if y == 7 else 500}">{y}</text>' for y in range(1, 11))
tc = w("la08", "ఏడో")
r7 = mj[6]
chart = (f'<svg width="1560" height="640" viewBox="0 0 1560 640" style="overflow:visible">{grid}{xl}'
         f'<path d="{pp}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" data-path="{t + .5:.2f},3.0" opacity=".55"/>'
         f'<path d="{pr}" fill="none" stroke="#ff8a4c" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" data-path="{t + .9:.2f},3.4"/>'
         f'<g data-in="{tc:.2f}"><line x1="{px(7):.0f}" x2="{px(7):.0f}" y1="{Y0}" y2="{Y0 + Hd}" stroke="#ff8a4c" stroke-width="2" stroke-dasharray="6 8"/><circle cx="{px(6.63):.0f}" cy="{py(405300):.0f}" r="16" fill="#ff8a4c"/></g>'
         f'<text x="{px(10) + 20:.0f}" y="{py(mj[9]["cum_op"]) + 10:.0f}" font-size="34" font-weight="700" fill="#ff8a4c" font-family="Anek Telugu" data-in="{t + 3.8:.2f}">రాములు</text>'
         f'<text x="{px(10) + 20:.0f}" y="{py(mj[9]["cum_paddy"]) + 10:.0f}" font-size="34" font-weight="700" fill="rgba(255,255,255,.8)" font-family="Anek Telugu" data-in="{t + 3.5:.2f}">సత్తయ్య</text></svg>')
pap(t, f'<div style="display:flex;justify-content:space-between;align-items:flex-end;width:1580px"><div>{k2("మొత్తం సంపాదన · 10 ఏళ్లు", t + .1)}<div class="h2" style="margin-top:14px">{m("రాములు ఎప్పుడు దాటాడు?", t + .3)}</div></div>'
    f'<div style="text-align:right" data-in="{tc + .3:.2f}"><div class="te acc" style="font-size:68px;font-weight:700">7వ ఏడాది</div><div class="sm" style="font-size:36px"><span data-in="{w("la08", "నాలుగు"):.2f}">₹4,74,886</span> vs <span data-in="{w("la08", "సత్తయ్యది"):.2f}">₹4,28,176</span></div></div></div>'
    f'<div style="margin-top:30px">{chart}</div>')
sfx(tc + .1, "hit", -12)
t = S("la09") - .1
pap(t, k2("7వ ఏడాది నుంచి · ప్రతి ఏడాది", t + .1) + f'<div class="hero acc" style="margin-top:20px" data-in="{t + .45:.2f}">+{roll(124779, t, w("la09", "లక్షా"))[0]}</div><div class="h2" style="margin-top:14px">{m("సత్తయ్య కంటే ఎక్కువ", w("la09", "ఎక్కువ") - .4)}</div>')
foot(S("la10") - .1, vid("sunset", 5, .8), lt(S("la10") + .1, "25–30 ఏళ్లు గెలలు", "నాలుగేళ్ల పంట కాదు", sub=("ముప్పై ఏళ్ల పింఛను", w("la11", "ముప్పై"))), move="out")
t = S("la12") - .1
foot(t, ph("ffb_pile"), like_dock(t + .1), move="in", low=False)
# ================= RISK =================
chapter("ri01", 6, "భయాలు"); CUR.update(ch=6, name="భయాలు")
t = S("ri02") - .1
T0[0] = t; pap(t, k2("గెలల ధర · టన్నుకి", t + .1) + vbars([("డిసెం 2023", 12534, w("ri02", "పన్నెండు"), ""), ("ఇప్పుడు", 22658, t + .5, "")], 22658, h=300, hl=0)
    + f'<div class="sm" style="margin-top:20px" data-in="{w("ri04", "ఏడో"):.2f}">ఆ ధర వస్తే · 7వ ఏడాది నెలకి <b class="num red" style="font-size:54px">₹7,059</b></div>', src="SOURCE · HANS INDIA · TELANGANA TODAY")
foot(S("ri05") - .1, ph("tanker"), lt(S("ri05") + .2, "ధర మన చేతిలో లేదు", "బయటి నూనె ధర · దిగుమతి పన్ను"), move="r")
t = S("ri06") - .1
pap(t, k2("ఈ ఏడాదే", t + .1) + f'<div style="display:flex;align-items:baseline;gap:50px;margin-top:26px"><span class="mid" data-in="{w("ri06", "సెప్టెంబర్"):.2f}">₹24,025</span><span class="mid mute" data-in="{w("ri06", "ఇప్పుడు"):.2f}">→</span><span class="mid red" data-in="{w("ri06", "ఇప్పుడు"):.2f}">₹22,658</span></div><div class="sm" style="margin-top:16px" data-in="{w("ri06", "సెప్టెంబర్"):.2f}">సెప్టెంబర్ 2026 → డిసెంబర్ 2026</div>')
t = S("ri07") - .1
foot(t, vid("intercrop", 5, .8), lt(t + .2, "రెండో భయం · నీళ్లు", None, (f'200–300 <span class="te" style="font-size:64px;font-weight:500">లీటర్లు</span>', w("ri07", "రెండు")), 140, ("ఒక్కో చెట్టుకి · రోజుకి", w("ri07", "రెండు") + .5)), move="in")
t = S("ri08") - .1
pap(t, k2("ఎకరానికి · రోజుకి", t + .1) + f'<div class="hero" style="margin-top:20px" data-in="{t + .45:.2f}">≈ {roll(14250, t, w("ri08", "పద్నాలుగు"), "")[0]}<span class="te" style="font-size:90px"> లీటర్లు</span></div><div class="h2" style="margin-top:20px">{m("బోరు ఎండితే · గెల ఆగుతుంది", w("ri08", "బోరు"))}</div>')
foot(S("ri09") - .1, ph("nursery"), lt(S("ri09") + .2, "మూడో భయం", "నాసి మొక్కలు", sub=("4 ఏళ్ల తర్వాత పీకేసి మళ్లీ నాటిన రైతులు ఉన్నారు", w("ri09", "నాలుగేళ్లు"))), move="l")
t = S("ri10") - .1
pap(t, f'<div class="h" style="font-size:96px">{m("<span class=mute>నాసి మొక్క = 4 ఏళ్లు వృథా</span>", t + .3)}{m("మొక్క ఎక్కడ కొంటున్నారో", w("ri10", "అందుకే"))}{m("<span class=acc>అదే ముఖ్యం</span>", w("ri10", "అదే"))}</div>', center=True)
foot(S("ri11") - .1, vid("fert", 6, .8), lt(S("ri11") + .2, "నాలుగో భయం · రోజు కూలీ", None, (f'<span style="opacity:.6">₹300</span> → ₹800–1,000', w("ri11", "ఇప్పుడు")), 120))
# ================= YOURS =================
chapter("yo01", 7, "మీ పొలానికి"); CUR.update(ch=7, name="మీ పొలానికి")
t = S("yo02") - .1
sq = ""
for k in range(4):
    ta = w("yo03", "ఒక్క") if k == 0 else w("yo03", "మిగతా") + .15 * k
    c = "var(--acc)" if k == 0 else "var(--green)"
    sq += f'<div style="text-align:center" data-in="{t + .5 + .12 * k:.2f}"><div style="width:250px;height:250px;border-radius:18px;border:2.5px dashed var(--line);position:relative"><div data-sx="{ta:.2f}" style="position:absolute;inset:-2px;border-radius:18px;background:{c};opacity:{1 if k == 0 else .85}"></div></div><div style="font-size:36px;font-weight:600;margin-top:18px" data-in="{ta:.2f}">{"ఆయిల్ పామ్" if k == 0 else "పాత పంట"}</div></div>'
pap(t, k2("3–4 ఎకరాలు ఉంటే", t + .1) + f'<div class="h2" style="margin-top:16px">{m("ఒకేసారి మొత్తం మార్చకండి", t + .3)}</div><div style="display:flex;gap:50px;margin-top:60px">{sq}</div>'
    f'<div class="sm" style="margin-top:36px" data-in="{w("yo04", "ఇల్లు"):.2f}">పాత పంటతో ఇల్లు నడుస్తుంది · ఈ ఎకరం నెమ్మదిగా పెరుగుతుంది</div>')
foot(S("yo05") - .1, vid("twofields", 3, .7), ltc(S("yo05") + .2, "lakshmi", "లక్ష్మి ప్రశ్నకి జవాబు", "నాలుగేళ్లు బతికించేది పాత పంట"))
foot(S("yo06") - .1, vid("intercrop", 2.5, .8), ltc(w("yo06", "రాములు"), "ramulu", "గుర్తుపెట్టుకోండి", "రైతు కష్టం ఈ లెక్కలో లేదు"))
# ================= VERDICT =================
chapter("ve01", 8, "మా తీర్పు"); CUR.update(ch=8, name="మా తీర్పు")
foot(S("ve02") - .1, vid("sunset", 2, .7), lt(S("ve02") + .1, "బంగారు చెట్టు కాదు · నష్టాల చెట్టూ కాదు", "ఓపిక ఉన్న రైతు పంట"), move="in")
t = S("ve03") - .1
rules = [("నీళ్లు ఉంటేనే వేయండి", "ve03", "ve04"), ("ప్రభుత్వ నర్సరీ మొక్కలే", "ve04", "ve05"), ("మొదటి 3 ఏళ్లు అంతర పంట", "ve05", "ve06"), ("ఎరువులు, బోరాన్ సమయానికి", "ve06", "ve07")]
li = "".join(f'<div class="li" data-in="{S(a) - .05:.2f}"><span class="n">0{k + 1}</span><span data-on="{S(a) - .05:.2f},{(S(b) - .1) if b != "ve07" else E("ve06") + 2:.2f}">{txt}</span></div>' for k, (txt, a, b) in enumerate(rules))
pap(t, k2("4 నియమాలు", t + .1) + f'<div style="margin-top:30px;width:1300px">{li}</div>')
for _, a, _ in rules: sfx(S(a), "swish", -10)
t = S("ve07") - .1
pap(t, f'<div style="display:grid;grid-template-columns:auto auto;gap:34px 70px;align-items:baseline"><span class="mid" data-in="{w("ve07", "రెండు"):.2f}">₹2,00,000</span><span class="h2" data-in="{w("ve07", "ఏడో"):.2f}">= 7వ ఏడాది అమ్మకం</span><span class="mid acc" data-in="{w("ve07", "నాలుగో"):.2f}">₹5,000</span><span class="h2" data-in="{w("ve07", "నాలుగో"):.2f}">= 4వ ఏడాది నెల లాభం</span></div>', center=True)
foot(S("ve08") - .1, vid("aerial", 2, .6), lt(S("ve08") + .2, "మీ వంతు · కామెంట్‌లో చెప్పండి", "మీ ఊర్లో ఎకరాకి ఎన్ని టన్నులు?"), move="none")
t = S("ve09") - .1
card(t, f'<div style="display:flex;flex-direction:column;align-items:center"><div data-sx="{t + .2:.2f}" style="width:150px;height:150px;border-radius:50%;background:#1e2226 url(LOGO) center/cover"></div><div class="num" style="font-size:64px;margin-top:30px" data-in="{t + .5:.2f}">Income Explains</div><div class="h2" style="margin-top:20px">{m("కొత్త లెక్కతో మళ్ళీ కలుద్దాం", t + .8)}</div></div>', center=True, xf=.5)
# ---------- finish ----------
SCN.sort(key=lambda s: s["start"])
for a, b in zip(SCN, SCN[1:]): a["end"] = b["start"]
SCN[-1]["end"] = DUR
for s in SCN:  # autofit: never freeze a clip's last frame
    v = s.get("video")
    if v:
        need = (s["end"] + s.get("xf", 0) - s["start"]); avail = v["n"] / 30 - v["off"]
        if need * v["rate"] > avail and "glass" in s.get("cls", "") and v["off"] > 0:
            v["off"] = 0; avail = v["n"] / 30
        if need * v["rate"] > avail:
            v["rate"] = round(avail / need, 3)
            if v["rate"] < .5: print("WARN clip too short", s["start"], v["dir"].split("/")[-1], v["rate"])
for s in SCN:  # split-ledger scenes: footage only on the left
    s.pop("split", False)  # v4: footage full width, ledger is a frosted panel on top
bad = [(s["start"], s["end"]) for s in SCN if s["end"] - s["start"] < .8]
print("scenes", len(SCN), "dur", DUR, "short:", bad)
os.makedirs(f"{EP}/graphics", exist_ok=True)
json.dump(SCN, open(f"{EP}/graphics/scenes.json", "w"), ensure_ascii=False)
json.dump(sorted(SFX, key=lambda x: x["t"]), open(f"{EP}/graphics/sfx.json", "w"))
