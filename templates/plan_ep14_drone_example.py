# EP14 drone - edit plan (premium style, from EP13 plan v5 helpers) (no chapter dots, top-right calc box, example-village intro). Based on v4 for engine_v3: footage + glass calculations, paper only for chapter cards, character portraits. Writes graphics/scenes.json + graphics/sfx.json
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
NCH = 7; HOLD = [0]
def add(start, html="", **kw):
    if "chapcard" not in kw.get("cls", ""): start = max(start, HOLD[0])
    SCN.append(dict(start=round(start, 3), html=html, **kw))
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
    add(t, paper(f'<div class="chap" style="display:flex;flex-direction:column;align-items:center"><div class="idx" data-in="{t + .1:.2f}">అధ్యాయం {n:02d} / {NCH:02d}</div><div class="t">{m(title, t + .25)}</div></div>', center=True), cls="paper chapcard", xf=.4)
    sfx(t, "whoosh", -4); HOLD[0] = t + 2.6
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


# ================= EP14 helpers =================
def wn(i, key, nth=1):  # nth occurrence of key in line i
    k = 0
    for x in W[i]:
        if key in x["text"]:
            k += 1
            if k == nth: return max(0, x["start"] - 0.12)
    raise KeyError((i, key, nth))
SAR = "background-position:50% 18%"
def sar(size=110, rnd=True): return pf("saroja", size, rnd, SAR)
def calcbox(title, rows, upto, tnew):
    h = f'<div class="calc"><div class="hd">{title}</div><div style="margin-top:8px">'
    for j, (lab, val, c, tt) in enumerate(rows[:upto]):
        a = f' data-in="{tt:.2f}"' if (j == upto - 1 and tnew) else ""
        h += f'<div class="rw"{a}><span class="lb">{lab}</span><span class="vl {c}">{val}</span></div>'
    return h + '</div></div>'
def calcfoot(t, src, title, rows, upto, move="in"):
    kw = dict(move=move, low=False, xf=.3, cls="gv")
    if isinstance(src, dict): kw["video"] = src
    else: kw["photo"] = src
    LAST.update(src=src, t=t)
    add(t, calcbox(title, rows, upto, True), **kw)
def big(v, t, cls="", pre="₹", suf=""):
    c, a = roll(v, t - .8, t, pre=pre, suf=suf)
    return f'<div class="hero {cls}" data-in="{a:.2f}">{c}</div>'
def duo(t, a, b):  # a/b = (who, what, valhtml, t_val, note, note_t, portrait)
    out = '<div class="duo" style="margin-top:46px">'
    for k, (who, what, val, tv, note, tn, por) in enumerate([a, b]):
        p = f'{sar(110)}' if por else ""
        out += (f'<div class="card" data-sx="{t + .25 + .2 * k:.2f}"><div style="display:flex;align-items:center;gap:22px">{p}<div class="who">{who}</div></div><div class="what">{what}</div>'
                f'<div class="val" data-in="{tv:.2f}">{val}</div>' + (f'<div class="note" data-in="{tn:.2f}">{note}</div>' if note else "") + '</div>')
    return out + '</div>'

# ================= HOOK =================
t = S("ho01") - .1
foot(t, ph("liftoff"), f'<div class="lt"><div class="kick" data-in="{t + .2:.2f}"><span class="bar" data-draw="{t + .2:.2f},.6"></span>వ్యవసాయ డ్రోన్ ప్యాకేజీ</div><div style="display:flex;align-items:baseline;gap:50px;margin-top:16px"><span class="num" style="font-size:120px;position:relative;color:rgba(255,255,255,.7)" data-in="{w("ho01", "పది"):.2f}">₹10 <span class="te" style="font-size:70px">లక్షలు</span><i data-draw="{w("ho01", "రెండు"):.2f},.5" style="position:absolute;left:-3%;top:50%;width:106%;height:7px;background:var(--acc);border-radius:4px;transform-origin:left"></i></span><span class="num" style="font-size:170px" data-in="{w("ho01", "రెండు"):.2f}">₹2 <span class="te" style="font-size:96px">లక్షలు</span></span></div><div class="kick" style="margin-top:16px" data-in="{w("ho01", "ఎనభై"):.2f}">80% ప్రభుత్వ సబ్సిడీ</div></div>', move="in")
t = S("ho02") - .1
foot(t, vid("sprayclose", 0, .7), lt(t + .2, "ఎకరాకి ₹400 · రోజుకి 15 ఎకరాలు", None, (cnt(6000, w("ho02", "ఆరు"), 1.0) + '<span class="te" style="font-size:80px;font-weight:500;opacity:.85"> / రోజు</span>', w("ho02", "ఆరు") - .1), 160), move="none")
foot(S("ho03") - .1, vid("aerial", 0, .8), lt(S("ho03") + .2, "వినడానికి బంగారు బిజినెస్", "సీజన్ అయ్యాక చేతిలో ఎంత?"), move="none")
t = S("ho04") - .1
pap(t, k2("ఒకే డ్రోన్ · రెండు సీజన్లు <span class='est'>అంచనా</span>", t + .1) + duo(t, ("మంచి సీజన్", "", f'<span class="grn">+{roll(168000, t, w("ho04", "లక్షా"))[0]}</span>', w("ho04", "లక్షా") - .3, "", 0, False),
    ("చెడ్డ సీజన్", "", '<span class="red te" style="font-weight:700">నష్టం</span>', w("ho04", "నష్టం"), "", 0, False)))
sfx(w("ho04", "నష్టం"), "hit", -14)
foot(S("ho05") - .1, vid("dronenear", 0, .8), lt(S("ho05") + .2, None, "ఆ తేడా ఎక్కడ వస్తుంది?"), move="in")
# ================= INTRO =================
foot(S("in01") - .1, ph("cm_monsoonvillage"), lt(S("in01") + .2, "మా ఉదాహరణ", "మొక్కజొన్న, వరి పండే ఒక పల్లె"), move="r")
foot(S("in02") - .1, vid("saroja", 0, .55), ltc(w("in02", "సరోజ"), "saroja", "మహిళా సంఘం సభ్యురాలు", "సరోజ"), move="none")
SCN[-1]["html"] = SCN[-1]["html"].replace("saroja.png);", "saroja.png);" + SAR + ";")
t = S("in03") - .1
foot(t, vid("manual", 0, .75), lt(t + .2, "ఊర్లో అందరూ", "వీపుకి మందు ట్యాంకు", sub=("సరోజ కల · ఆకాశంలో ఎగిరే స్ప్రేయర్", w("in03", "ఆకాశంలో"))), move="in")
t = S("in04") - .1
pap(t, f'<div class="sm" data-in="{t + .1:.2f}">భర్త అడిగాడు</div><div class="h" style="margin-top:6px">{m("“అది ఆడవాళ్ల పనా?”", t + .3)}</div>'
    f'<div style="display:flex;align-items:center;gap:30px;margin-top:56px" data-in="{w("in04", "నవ్వింది"):.2f}">{sar(140)}<div><div class="sm">సరోజ నవ్వింది</div><div class="h2 acc" data-in="{w("in04", "పదిహేను"):.2f}">“15 రోజుల ట్రైనింగ్. తర్వాత చూద్దాం.”</div></div></div>', bg=vid("saroja", 3, .6))
t = S("in05") - .1; ts_ = w("in05", "సబ్") - .9
foot(t, vid("spraywide", 0, .7), f'<div data-out="{ts_ - .3:.2f}">' + lt(t + .2, "ప్రతి వారం", "ఒక పల్లె వ్యాపారం · ప్రతి రూపాయి లెక్క") + '</div>' + sub_dock(ts_), move="in")
foot(S("in06") - .1, vid("aerial", 4, .8), lt(S("in06") + .2, "సరోజ · మోడల్ పాత్ర", "అంకెలు నిజమైన స్కీములు, రేట్ల నుంచి"), move="none")
# ================= CH1 SUBSIDY =================
chapter("sb01", 1, "₹2 లక్షల అసలు నిజం"); CUR.update(ch=1, name="₹2 లక్షల అసలు నిజం")
t = S("sb01") - .1
pap(t, f'<div class="h">{m("80% సబ్సిడీ", t + .2)}{m("<span class=acc>అందరికీ కాదు</span>", w("sb01", "అందరికీ"))}</div>', center=True, bg=vid("shg", 0, .6))
t = S("sb02") - .1
pap(t, k2("నమో డ్రోన్ దీదీ స్కీము", t + .1) + f'<div class="h" style="margin-top:20px">{m("మహిళా స్వయం సహాయక", w("sb02", "మహిళా"))}{m("సంఘాలకి <span class=acc>మాత్రమే</span>", w("sb02", "సంఘాలకి"))}</div>', bg=vid("shg", 4, .6))
t = S("sb03") - .1
bar = (f'<div style="display:flex;width:1400px;height:96px;border-radius:16px;overflow:hidden;margin-top:40px">'
       f'<div style="width:80%;background:var(--green);transform-origin:left" data-draw="{w("sb03", "ఎనభై"):.2f},1.0"></div><div style="width:20%;background:var(--acc);transform-origin:left" data-draw="{w("sb04", "రెండు"):.2f},.6"></div></div>'
       f'<div style="display:flex;width:1400px;margin-top:22px"><div style="width:80%" data-in="{w("sb03", "ఎనిమిది"):.2f}"><div class="mid grn" style="font-size:96px">₹8,00,000</div><div class="sm">కేంద్రం · 80% (గరిష్టం ₹8 లక్షలు)</div></div>'
       f'<div style="width:20%" data-in="{w("sb04", "రెండు"):.2f}"><div class="mid acc" style="font-size:96px">₹2L</div><div class="sm" data-in="{w("sb04", "లోన్"):.2f}">సంఘం · లోన్‌తో</div></div></div>')
pap(t, k2("₹10 లక్షల డ్రోన్ ప్యాకేజీ", t + .1) + bar, src="SOURCE · NAMO DRONE DIDI GUIDELINES · MoA&FW", bg=vid("dronenear", 2, .6))
t = S("sb05") - .1
foot(t, ph("cm_dronefield"), lt(t + .2, "ఒక్కరే రైతు కొంటే · SMAM", None, ("40–50%", w("sb05", "నలభై")), 160, ("మీ జేబులోంచి ₹5–6 లక్షలు", w("sb06", "ఐదు"))), move="in")
t = S("sb07") - .1
pap(t, k2("గమనిక", t + .1) + f'<div class="h2" style="margin-top:20px">{m("స్కీము గడువు 2025-26తో ముగిసింది", w("sb07", "గడువు"))}</div><div class="sm" style="margin-top:30px" data-in="{w("sb07", "సెర్ప్"):.2f}">కొత్త దరఖాస్తులు? → మీ జిల్లా సెర్ప్ (SERP) ఆఫీసు</div>', bg=ph("cm_monsoonvillage"))
# ================= CH2 PACKAGE =================
chapter("pk01", 2, "ప్యాకేజీలో ఏముంది"); CUR.update(ch=2, name="ప్యాకేజీలో ఏముంది")
foot(S("pk01") - .1, ph("batterytable"), lt(S("pk01") + .2, "సరోజ సంఘానికి", "వచ్చిన ప్యాకేజీ"), move="in")
PK = [("డ్రోన్ · స్ప్రే ట్యాంకు", "✓", "grn", w("pk02", "డ్రోన్")), ("అదనపు బ్యాటరీ సెట్లు", "4", "", w("pk02", "నాలుగు")), ("ఛార్జర్", "✓", "grn", w("pk02", "ఛార్జర్")),
      ("పైలట్ ట్రైనింగ్", "15 రోజులు", "", w("pk03", "పదిహేను")), ("ఇన్సూరెన్స్", "1వ ఏడాది", "", w("pk03", "ఇన్సూరెన్స్")), ("మెయింటెనెన్స్", "2 ఏళ్లు", "", w("pk03", "మెయింటెనెన్స్"))]
for k in range(len(PK)):
    calcfoot(PK[k][3] - .05 if k else S("pk02") - .1, vid("battery", 0 if k < 3 else 4, .7) if k < 3 else vid("dronenear", 5, .6), "ప్యాకేజీలో", PK, k + 1, move="none")
foot(S("pk04") - .1, vid("spraywide2", 0, .8), lt(w("pk04", "అసలు"), "డ్రోన్ చేతికి వచ్చింది", "అసలు ప్రశ్న: పని ఎంత వస్తుంది?"), move="in")
# ================= CH3 DAY =================
chapter("dy01", 3, "ఒక్క రోజు లెక్క"); CUR.update(ch=3, name="ఒక్క రోజు లెక్క")
foot(S("dy01") - .1, ph("liftoff"), lt(S("dy01") + .2, "ఉదయం 6:00", "సీజన్‌లో ఒక రోజు"), move="out")
t = S("dy02") - .1
pap(t, k2("ఒక ఎకరం మందు కొట్టడానికి", t + .1) + duo(t, ("డ్రోన్", "", f'<span class="acc">10 <span class="te" style="font-size:70px">నిమిషాలు</span></span>', w("dy02", "పది"), "", 0, False),
    ("మనిషి", "వీపు స్ప్రేయర్", f'2+ <span class="te" style="font-size:70px">గంటలు</span>', w("dy02", "రెండు"), "", 0, False)), bg=vid("sprayclose", 4, .6))
t = S("dy03") - .1
foot(t, vid("mix", 0, .8), lt(t + .2, "కానీ", "రోజంతా ఎగరదు", sub=("బ్యాటరీ మార్చాలి · మందు కలపాలి · పొలం మారాలి", w("dy03", "బ్యాటరీ"))), move="in")
t = S("dy04") - .1
pap(t, k2("మా లెక్క · ఒక రోజు <span class='est'>అంచనా</span>", t + .1) + f'<div class="eq" style="font-size:64px;margin-top:30px" data-in="{w("dy04", "పదిహేను"):.2f}">15 <span class="te" style="font-size:46px;color:var(--ink2)">ఎకరాలు</span> <span class="op">×</span> <span data-in="{w("dy04", "నాలుగు"):.2f}">₹400</span></div>'
    + f'<div class="rule" style="width:760px;margin:34px 0" data-draw="{wn("dy04", "రోజుకి", 2) - .3:.2f},.6"></div>' + big(6000, w("dy04", "ఆరు"), "acc") , bg=vid("spraywide", 3, .6))
foot(S("dy05") - .1, ph("maizespray"), lt(S("dy05") + .2, "మందు ఖర్చు రైతుదే", "సరోజకి: కొట్టినందుకు చార్జీ మాత్రమే"), move="in")
# ================= CH4 SEASON =================
chapter("se01", 4, "సీజన్ మొత్తం"); CUR.update(ch=4, name="సీజన్ మొత్తం")
t = S("se02") - .1
T0[0] = t; pap(t, k2("ఏడాదికి పని దినాలు <span class='est'>అంచనా</span>", t + .1) + vbars([("ఖరీఫ్", 45, w("se02", "నలభై"), ""), ("రబీ", 35, w("se02", "ముప్పై"), "")], 45, unit="", h=300, hl=None)
    + f'<div class="h2" style="margin-top:30px" data-in="{w("se02", "ఎనభై"):.2f}">= <span class="acc">80 రోజులు</span></div>', bg=ph("cm_dronepaddy"))
t = S("se03") - .1
pap(t, f'<div class="eq" style="font-size:60px;color:var(--ink2)" data-in="{t + .1:.2f}">80 <span class="te" style="font-size:44px">రోజులు</span> <span class="op">×</span> 15 <span class="te" style="font-size:44px">ఎకరాలు</span></div><div class="mid" style="margin-top:20px" data-in="{w("se03", "పన్నెండు"):.2f}">1,200 <span class="te" style="font-size:64px">ఎకరాలు</span></div>'
    + f'<div class="rule" style="width:760px;margin:34px 0" data-draw="{S("se04"):.2f},.6"></div><div class="eq" style="font-size:50px;color:var(--ink2)" data-in="{S("se04"):.2f}">× ₹400 <span class="te" style="font-size:40px">= ఏడాది అమ్మకం</span></div>' + big(480000, w("se04", "లక్షల")), center=True, bg=vid("aerial", 2, .6))
SE = [("అమ్మకం", "₹4,80,000", "", S("se05")), ("సహాయకుడు", "− ₹40,000", "red", w("se06", "నలభై")), ("వాహనం", "− ₹48,000", "red", w("se07", "నలభై")), ("జనరేటర్ డీజిల్", "− ₹24,000", "red", w("se08", "ఇరవై")),
      ("రిపేర్లు", "− ₹40,000", "red", w("se09", "నలభై")), ("ఇన్సూరెన్స్", "− ₹25,000", "red", w("se10", "ఇరవై")), ("బ్యాటరీ నిధి", "− ₹60,000", "red", w("se11", "అరవై")), ("లోన్ వాయిదా", "− ₹75,000", "red", w("se12", "డెబ్బై"))]
SRC = [vid("spraywide2", 3, .7), vid("mix", 4, .7), ph("plots"), ph("batterytable"), vid("dronenear", 3, .7), ph("cm_droneexpo"), vid("battery", 5, .7), ph("liftoff")]
for k in range(len(SE)):
    calcfoot((S(["se05", "se06", "se07", "se08", "se09", "se10", "se11", "se12"][k]) - .1), SRC[k], "ఏడాది లెక్క <span style='opacity:.7'>· అంచనా</span>", SE, k + 1, move="in" if k % 2 else "out")
t = S("se13") - .1
pap(t, k2("మొత్తం ఖర్చు", t + .1) + f'<div class="hero red" style="margin-top:16px" data-in="{w("se13", "మూడు") - .2:.2f}">{roll(312000, t, w("se13", "మూడు"))[0]}</div>', bg=ph("liftoff"))
t = S("se14") - .1
pap(t, f'<div style="display:flex;align-items:center;gap:26px" data-in="{t + .1:.2f}">{sar(110)}<span class="h2" style="font-size:52px">ఏడాదికి సరోజ చేతికి</span></div>' + big(168000, w("se14", "లక్షా"), "grn")
    + f'<div style="display:flex;gap:90px;margin-top:30px"><div data-in="{w("se14", "నెలకి"):.2f}"><span class="sm">నెలకి ≈ </span><span class="mid acc" style="font-size:84px">₹14,000</span></div><div data-in="{w("se15", "రెండు"):.2f}"><span class="sm">పని దినానికి </span><span class="mid" style="font-size:84px">₹2,100</span></div></div>', bg=vid("sprayclose", 5, .6))
sfx(w("se14", "లక్షా") + 1.0, "ding", -12)
t = S("se16") - .1
foot(t, ph("sunsetrest"), f'<div style="position:absolute;left:0;right:0;top:150px;text-align:center"><div class="kick" style="justify-content:center" data-in="{t + .2:.2f}">కామెంట్‌లో చెప్పండి</div><div class="ttl">{m("మీ ఊర్లో ఇది మంచి సంపాదనా?", t + .35)}</div></div>' + like_dock(t + .8), move="in", low=False)
# ================= CH5 LEAKS =================
chapter("lk01", 5, "డబ్బు ఎక్కడ కారిపోతుంది"); CUR.update(ch=5, name="డబ్బు ఎక్కడ కారిపోతుంది")
foot(S("lk01") - .1, vid("aerial", 6, .8), lt(S("lk01") + .2, "అసలు భయం", "డబ్బు ఎక్కడ కారిపోతుంది?"), move="none")
foot(S("lk02") - .1, ph("raintarp"), lt(S("lk02") + .2, "01 · వర్షం", "వర్షం పడితే డ్రోన్ ఎగరదు"), move="in")
foot(S("lk03") - .1, ph("plots"), lt(S("lk03") + .2, "02 · చిన్న కమతాలు", "అర ఎకరానికీ అదే ప్రయాణం"), move="out")
foot(S("lk04") - .1, vid("manual", 5, .8), lt(S("lk04") + .2, "03 · పోటీ", "వీపు స్ప్రేయర్ · దాదాపు సగం రేటు"), move="in")
foot(S("lk05") - .1, vid("battery", 3, .8), lt(S("lk05") + .2, "04 · బ్యాటరీ", "ఒక్క సెట్ పాడైతే వేలు పోతాయి"), move="in")
t = S("lk06") - .1
pap(t, k2("ఒకే సరోజ · రెండు సీజన్లు <span class='est'>అంచనా</span>", t + .1) + duo(t, ("మంచి సీజన్", "80 రోజులు · 15 ఎకరాలు", '<span class="grn">+₹1,68,000</span>', t + .4, "", 0, False),
    ("చెడ్డ సీజన్", f'<span data-in="{w("lk06", "యాభై"):.2f}">50 రోజులు · 12 ఎకరాలు</span>', f'<span class="red">{cnt(30000, w("lk07", "ముప్పై"), 1.0, "−₹")}</span>', w("lk07", "ముప్పై") - .2,
     "అమ్మకం ₹2,40,000 · ఖర్చు ₹2,70,000", w("lk07", "అమ్మకం"), False)), bg=ph("raintarp"))
sfx(w("lk07", "ముప్పై"), "hit", -14)
foot(S("lk08") - .1, vid("spraywide2", 5, .8), lt(S("lk08") + .2, "అదే డ్రోన్ · అదే సరోజ", "తేడా అంతా పని దొరకడంలోనే"), move="in")
# ================= CH6 SETUP =================
chapter("st01", 6, "డబ్బు మిగిల్చే సెటప్"); CUR.update(ch=6, name="డబ్బు మిగిల్చే సెటప్")
foot(S("st01") - .1, ph("cm_droneexpo"), ltc(w("st01", "సరోజ"), "saroja", "పని ఎలా దొరుకుతుంది?", "సరోజ నేర్చుకున్న 3 పాఠాలు"), move="in")
SCN[-1]["html"] = SCN[-1]["html"].replace("saroja.png);", "saroja.png);" + SAR + ";")
foot(S("st02") - .1, ph("maizespray"), lt(S("st02") + .2, "01", "ఎరువుల డీలర్ · FPO టై-అప్", sub=("మందు కొన్న చోటే డ్రోన్ బుకింగ్", w("st02", "మందు"))), move="out")
foot(S("st03") - .1, ph("plots"), lt(S("st03") + .2, "02", "ఒకే రోజు · ఒకే ఊరు", sub=("పక్కపక్క పొలాలు కలిపి బుకింగ్", w("st03", "పక్కపక్క"))), move="in")
foot(S("st04") - .1, vid("sprayclose", 5, .8), lt(S("st04") + .2, "03", "నానో యూరియా · కొత్త పనులు", sub=("సీజన్ పొడవు పెరుగుతుంది", w("st04", "సీజన్"))), move="none")
t = S("st05") - .1
pap(t, k2("సెటప్‌తో · ఏడాదికి <span class='est'>అంచనా</span>", t + .1) + f'<div class="eq" style="font-size:60px;margin-top:26px" data-in="{w("st05", "వంద"):.2f}">100 <span class="te" style="font-size:44px;color:var(--ink2)">రోజులు</span> <span class="op">×</span> <span data-in="{w("st05", "పద్దెనిమిది"):.2f}">18 <span class="te" style="font-size:44px;color:var(--ink2)">ఎకరాలు</span></span></div>'
    + f'<div class="hero grn" style="margin-top:20px" data-in="{w("st05", "మూడున్నర") - .3:.2f}">≈ {roll(350000, t, w("st05", "మూడున్నర"))[0]}</div><div class="sm" data-in="{w("st05", "మూడున్నర") + .6:.2f}">మామూలు లెక్క ₹1,68,000 · దాదాపు రెట్టింపు</div>', bg=vid("aerial", 1, .6))
sfx(w("st05", "మూడున్నర") + 1.0, "ding", -12)
foot(S("st06") - .1, vid("aerial", 5, .7), lt(w("st06", "బుకింగ్"), "అసలు బిజినెస్", "డ్రోన్ కాదు · బుకింగ్ నెట్‌వర్క్"), move="none")
# ================= CH7 VERDICT =================
chapter("vd01", 7, "మా తీర్పు"); CUR.update(ch=7, name="మా తీర్పు")
foot(S("vd01") - .1, ph("sunsetrest"), lt(S("vd01") + .2, None, "₹2 లక్షల డ్రోన్ మంచిదేనా?"), move="in")
t = S("vd02") - .1
pap(t, duo(t, ("మహిళా సంఘం", "80% సబ్సిడీ · పెట్టుబడి ₹2 లక్షలు", '<span class="grn te" style="font-weight:700">అవును</span>', w("vd02", "అవును"), "≈ 2 ఏళ్లలో పెట్టుబడి వెనక్కి", w("vd02", "రెండేళ్లలో"), False),
    ("ఒక్కరే రైతు", f'<span data-in="{w("vd03", "ఐదారు"):.2f}">40–50% · పెట్టుబడి ₹5–6 లక్షలు</span>', '<span class="red">₹80,000<span class="te" style="font-size:54px">/ఏడాది</span></span>', w("vd03", "ఎనభై"), "5–6 ఏళ్లకి పెట్టుబడి వెనక్కి", w("vd03", "ఐదారేళ్లు"), False)), bg=vid("spraywide", 6, .6))
foot(S("vd04") - .1, ph("plots"), lt(S("vd04") + .2, "కొనే ముందు ఒక్క పని", "చుట్టూ 10 ఊర్లు · ఎన్ని ఎకరాలు ఇస్తారు?"), move="out")
t = S("vd05") - .1
pap(t, f'<div class="hero acc">{m("1,000+", t + .2)}</div><div class="h2" style="margin-top:10px">{m("ఎకరాలు దాటితేనే డ్రోన్ కొనండి", t + .5)}</div>', center=True, bg=vid("dronenear", 6, .6))
foot(S("vd06") - .1, vid("sprayclose", 3, .7), lt(S("vd06") + .2, "మీ వంతు · కామెంట్‌లో చెప్పండి", "మీ ఊర్లో ఎకరాకి ఎంత తీసుకుంటున్నారు?"), move="in")
t = S("vd07") - .1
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
