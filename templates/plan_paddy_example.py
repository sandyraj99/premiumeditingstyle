# EP11 · 1 ఎకరం వరి · edit plan -> graphics/scenes.json + sfx.json
import os, re
EP = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{EP}/plan_head.py").read().replace('EP = os.path.dirname(os.path.abspath(__file__))', f'EP = "{EP}"'))
SCR = json.load(open(f"{EP}/script.json")); ORD = [l["id"] for l in SCR]; LN = {l["id"]: l for l in SCR}
nxt = lambda sid: ORD[ORD.index(sid) + 1] if ORD.index(sid) + 1 < len(ORD) else None
def endof(sid):
    n = nxt(sid); return S(n) if n and LN[n]["scene"] == LN[sid]["scene"] else E(sid) + 0.2
def endafter(sid): return endof(sid)

CH = [("deal",1,"ఒకే గట్టు, రెండు పొలాలు"),("weigh",2,"తూకం చీటీ"),("harvest",3,"కోత రోజు"),("green",4,"పచ్చని పొలం ఖర్చు"),
      ("plant",5,"నారు నుంచి నాట్లు"),("plough",6,"దుక్కి"),("own",7,"అసలు లెక్క"),("owner",8,"యజమాని ప్రశ్న"),
      ("swing",9,"తూకం మారితే"),("rent",10,"కౌలు ఎంత చెప్పాలి?"),("end",11,"చివరి మాట")]

# footage lines: sid -> (media, eyebrow, headline)   media "v:clip@off" or "key:i"
F = {
 "h02": ("v:petrol", "తిరుగు దారిలో", "పెట్రోలు <span class='gold'>₹300</span>"),
 "h03": ("v:petrol@4.2", "", "ఇదీ <span class='red'>మిగల్లేదు?</span>"),
 "h06": ("v:dusk", "తేడా", "ఒక్క <span class='gold'>మాట</span>"),
 "h07": ("v:watch@2.5", "పంట బాగుంది · ధర వచ్చింది", "డబ్బులు <span class='red'>ఎక్కడికి?</span>"),
 "h08": ("v:ledger", "", "ప్రతి రూపాయి <span class='gold'>లెక్క</span>"),
 "d01": ("bund:2", "ఒకే గట్టు", ""),
 "d03": ("v:women@0", "ఒకే కాలువ · ఒకే యంత్రం", ""),
 "d05": ("village:3", "మీరే కౌలు రైతు", ""),
 "d07": ("paddyfield:6", "మీకు తెలిసింది", "ఎన్ని <span class='gold'>బస్తాలు</span> పండుతాయి · అంతే"),
 "d08": ("v:pour@5.6", "వెనక్కి వెళ్దాం", "అమ్మిన రోజు <span class='gray'>→</span> దుక్కి"),
 "d09": ("bund:1", "చివరికి మీ చేతిలో", "కౌలు ఎంత చెప్పాలి? · <span class='gold'>ఓ లెక్క</span>"),
 "w01": ("grain:5", "తూకం దగ్గర నుంచి", "ఇదిగో <span class='gold'>తూకం చీటీ</span>"),
 "w03": ("grain:4", "ఇవి బియ్యం కాదు", "పొట్టు తీయని <span class='gold'>వడ్లు</span>"),
 "w04": ("procure:3", "బస్తా బరువు ఊరికో రకం", "అందుకే <span class='gold'>తూకం</span> మాత్రమే"),
 "s01": ("paddyfield:4", "చీటీ మీద కనిపించేది", "అమ్మిన మొత్తం · <span class='red'>ఖర్చు కాదు</span>"),
 "s05": ("village:4", "మీ ఊరి రేటు వేసి", "<span class='gold'>మీ లెక్క</span> మీరే చూసుకోండి"),
 "s06": ("harvester:0", "అసలు పెద్ద ఖర్చు", "ఎక్కడ <span class='red'>దాక్కుంది?</span>"),
 "k01": ("v:watch@6.3", "కోత అయిపోయింది", ""),
 "k02": ("harv2:1", "రెండు లెక్కలు", "కోత · <span class='gold'>రవాణా</span>"),
 "k06": ("cash:1", "వడ్ల డబ్బు", "ఇంకా <span class='red'>ఖాతాలో పడలేదు</span>"),
 "k07": ("procure:2", "బండి కిరాయి ఇప్పుడే", "చేతిలో లేకపోతే <span class='red'>అప్పు</span>"),
 "g01": ("paddyfield:2", "రెండు నెలల ముందు", ""),
 "g02": ("v:bund", "దగ్గరికెళ్తే", "రైతు ఆకు <span class='gold'>తిప్పి చూస్తున్నాడు</span>"),
 "g03": ("leaf:0", "మచ్చ కనిపిస్తే", "మందు · <span class='red'>మనిషి</span>"),
 "g04": ("spray:2", "అమ్మే రోజు దాకా", "ఈ ఖర్చు <span class='red'>ఆగదు</span>"),
 "g09": ("paddyfield:9", "వరితో పాటు", "ఇంకోటి <span class='gold'>పెరుగుతుంది</span>"),
 "g12": ("plough:2", "ఇంకా రాలేదు", "దుక్కి <span class='red'>ఖర్చు</span>"),
 "p01": ("v:seedhands", "", ""),
 "p02": ("nursery:0", "విత్తనం · నారుమడి · నారు కట్టలు", ""),
 "p06": ("v:women", "", ""),
 "p08": ("v:plant@4", "గుర్తుపెట్టుకోండి", "నాట్లు <span class='gold'>₹4,500</span>"),
 "u01": ("v:tractor", "దుక్కి · దమ్ము", "గట్టుకి <span class='red'>గండి</span>"),
 "u05": ("paddyfield:7", "ఇప్పటిదాకా", "ఏ ఖర్చు <span class='gold'>పెద్దది?</span>"),
 "u09": ("transplant:0", "బోరు మోటారు కాలితే", "ఆ ఖర్చు <span class='red'>విడిగా రాయండి</span>"),
 "o02": ("grain:3", "చేతిలో మిగిలింది", "ఇంటి కూలి · భూమి కౌలు విలువ <span class='gold'>కలిసే</span>"),
 "o03": ("v:drone@0", "గట్టు దాటి అటు", "అక్కడా <span class='gold'>₹20,208</span>"),
 "o07": ("v:petrol@0", "₹300 పెట్రోలు − ₹208", "<span class='red'>₹92</span> వేరే డబ్బులోంచి"),
 "o08": ("v:dusk@5", "నాలుగు నెలల కష్టం", "<span class='red'>₹208</span>"),
 "o10": ("paddyfield:8", "ఒక మనిషి లెక్క", "<span class='gold'>మర్చిపోయాం</span>"),
 "r01": ("paddyfield:5", "మీరే యజమాని", ""),
 "r03": ("village:5", "", "<span class='gold'>నేనే</span> చేసుకుంటా"),
 "r07": ("v:ledger@5.5", "చేతిలో ₹20,208", "కష్టానికి అదనంగా <span class='red'>₹208</span>"),
 "r09": ("paddyfield:3", "ప్రతి కౌలు రైతుకీ ₹208?", "<span class='red'>కానే కాదు</span>"),
 "q01": ("grain:5", "ఖర్చులు అలాగే", "తూకం ఒక్కటే <span class='gold'>మారుద్దాం</span>"),
 "q07": ("harvester:0", "ఎందుకు 23?", "కౌలు రైతు <span class='red'>అంచు</span>"),
 "q08": ("v:women@4", "గుర్తుందా?", "నాట్లు <span class='gold'>₹4,500</span>"),
 "n01": ("bund:0", "మళ్లీ ఆ గట్టు దగ్గర", ""),
 "n03": ("procure:3", "గత పంటల తూకం", "ఈసారి <span class='gold'>25 క్వింటాళ్లు</span> · అంచనా"),
 "n06": ("transplant:2", "ఇంట్లో అనుకున్నది", "కనీసం <span class='sage'>₹10,000</span> మిగలాలి"),
 "n11": ("village:0", "మీ ఊరి కౌలు", "ఇదే అని <span class='red'>చెప్పలేను</span>"),
 "n12": ("straw:0", "విడిగా కలపండి", "<span class='red'>− వడ్డీ</span> · <span class='sage'>+ గడ్డి</span> · <span class='sage'>+ సాయం</span>"),
 "e01": ("procure:2", "వరి ఎలా పండింది?", "ఇన్ని <span class='gold'>బస్తాలు</span>"),
 "e02": ("cash:1", "ఇంకో ప్రశ్న", "మళ్లీ పంటకి <span class='red'>అప్పు</span> కావాలా?"),
 "e07": ("v:watch", "", ""),
}
MOVES = ["in", "r", "out", "l"]
def media(k, i):
    if k.startswith("v:"):
        n, _, off = k[2:].partition("@"); return dict(video=vid(n, float(off or 0)))
    return dict(photo=k, move=MOVES[i % 4])
def card(sid, html, a=None, b=None, photo=None, video=None, full=True):
    srcs = re.findall(r'<div class="src">.*?</div>', html); html = re.sub(r'<div class="src">.*?</div>', '', html) + "".join(srcs)
    a = a if a is not None else S(sid); b = b if b is not None else endof(sid)
    if photo or video: add(a, b, html, photo=photo, video=video, full=full, xf=0.2)
    else: add(a, b, html, cls="dark", xf=0.2)
def like(t0):
    sfx(t0 + 1.4, "like", -2)
    return (f'<div class="sub" data-in="{t0}" data-out="{t0+4.5}"><div class="ic">♥</div><div class="tx">ఉపయోగపడితే</div>'
            f'<div class="bt" data-out="{t0+1.4}">LIKE</div></div>'
            f'<div class="sub" data-in="{t0+1.4}" data-out="{t0+4.5}" style="opacity:0"><div class="ic">♥</div><div class="tx">ఉపయోగపడితే</div><div class="bt done">LIKED ✓</div><div class="bt" style="background:var(--gold);color:#1b1714">SHARE</div></div>')
def chit(x, y, label, kg, amt, t, col="gold", w=560):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:36px 40px;background:#f3eee4;color:#1b1714;border-radius:6px;'
            f'box-shadow:0 30px 60px rgba(0,0,0,.5);transform:rotate(-1.5deg)" data-in="{t}">'
            f'<div style="font-family:IBM Plex Mono;font-size:22px;letter-spacing:.16em;color:#7b7266">TUKAM · SAMPLE</div>'
            f'<div class="te0" style="font-size:44px;margin-top:10px">{label}</div>'
            f'<div style="border-top:2px dashed #b9ae9c;margin:20px 0"></div>'
            f'<div class="row" style="justify-content:space-between;font-size:34px;font-weight:700"><span>బరువు</span><span class="big" style="font-size:44px">{kg}</span></div>'
            f'<div class="row" style="justify-content:space-between;font-size:34px;font-weight:700;margin-top:16px"><span>మొత్తం</span><span class="big" style="font-size:64px;color:{"#9c2f26" if col=="red" else "#8a6a1f"}">{amt}</span></div></div>')
SRC_MSP = "CCEA · KHARIF MSP 2026-27 · 13 MAY 2026"
SRC_T = "TIJER VOL 12 ISSUE 4 · APRIL 2025 · TABLE 2 · COST A1"

SPECIAL = {}
def sp(*sids):
    def deco(fn):
        SPECIAL[sids[0]] = fn
        for x in sids[1:]: SPECIAL[x] = lambda s: None
        return fn
    return deco

# ---------------- HOOK ----------------
@sp("h01")
def _(sid):
    t = w(sid, "యాభై")
    sfx(0.05, "thud", 0)
    add(0, endof(sid), lt(("నమూనా రసీదు · 1 ఎకరం వడ్లు", 0.3), cnt(56143, t, 1.3, pre="₹", cls="gold", size=170)), video=vid("pour", 0))
@sp("h04")
def _(sid):
    t = w(sid, "ఇరవై")
    add(S(sid), endof(sid), lt(("గట్టుకి అటు పక్క · అదే పంట", S(sid) + .2), cnt(20000, t, .5, pre="₹", cls="sage", size=170)
        + head("మిగిలాయి", t + .5, 64)), video=vid("drone", 0))
@sp("h05")
def _(sid):
    ts = [w(sid, "ధర"), w(sid, "తూకం"), w(sid, "ఖర్చు")]
    add(S(sid), endof(sid), '<div class="lt">' + "".join(f'<div style="margin-top:18px" data-in="{t}"><span class="pill gold" style="font-size:52px">ఒకే {x}</span></div>' for t, x in zip(ts, ["ధర", "తూకం", "ఖర్చు"])) + "</div>", video=vid("drone", 4.7))
    for t in ts: sfx(t, "pop", -6)

# ---------------- DEAL ----------------
@sp("d02", "d04")
def _(sid):
    a = S(sid); t3, t4a, t4b = w("d02", "రెండూ"), w("d04", "పేరు"), w("d04", "కౌలుకి")
    col = lambda x, lab, sub_, t, c: (f'<div style="position:absolute;left:{x}px;top:250px;width:700px;height:520px;border:2px solid var(--line);border-radius:18px;'
        f'background:linear-gradient(180deg,rgba(143,174,127,.18),rgba(143,174,127,.04))" data-in="{a+.2}">'
        f'<div class="te0" style="position:absolute;left:40px;top:40px;font-size:40px;color:var(--gray)">1 ఎకరం</div>'
        f'<div class="head {c}" style="position:absolute;left:40px;bottom:120px;font-size:96px" data-in="{t}">{lab}</div>'
        f'<div class="te0" style="position:absolute;left:40px;bottom:50px;font-size:38px;color:var(--gray)" data-in="{t}">{sub_}</div></div>')
    html = f'''<div class="eyebrow te" style="position:absolute;left:200px;top:150px" data-in="{a}">— ఒకే రోజు నాట్లు · ఒకే కాలువ · ఒకే యంత్రం</div>
 {col(200, "సొంతం", "పేరు మీదే భూమి", t4a, "sage")}{col(1020, "కౌలు", "ఒక పంటకి", t4b, "gold")}
 <div style="position:absolute;left:955px;top:230px;width:10px;height:560px;background:#6b5a3e;border-radius:5px" data-draw="{a+.3},.6"></div>
 <div class="te0" style="position:absolute;left:0;right:0;top:820px;text-align:center;font-size:40px;color:var(--gray)" data-in="{t3}">గట్టు</div>'''
    card(sid, html, b=S("d03")); card("d04", html, a=S("d04"), b=S("d05"))
    sfx(t4a, "pop", -6); sfx(t4b, "pop", -6)
@sp("d06")
def _(sid):
    t = w(sid, "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— పొలం చూపించినాయన అడిగింది</div>
 <div class="head" style="font-size:90px;margin-top:40px" data-in="{S(sid)+.4}">"ఈ పంటకి</div>
 <div style="margin-top:10px">{cnt(20000, t, 1.0, pre="₹", cls="gold", size=220)}</div>
 <div class="head" style="font-size:90px" data-in="{t+.6}">ఇస్తావా?"</div></div>''')
@sp("d10", "d11")
def _(sid):
    t = S("d11")
    add(S(sid), endof("d11"), lt(("ప్రతి వారం · ఒక పల్లె పని", S(sid) + .2), head("ప్రతి రూపాయి <span class='gold'>లెక్కతో</span>", S(sid) + .4, 84)
        + pill("పంటలు · పశువులు · కోళ్లు", S(sid) + 1.2, "gold", 38)) + sub(t + .2), photo="village:2", move="in")

# ---------------- WEIGH ----------------
@sp("w02")
def _(sid):
    a = S(sid); t1, t2 = w("w02", "రెండు"), w("w02", "ఇరవై")
    sfx(a + .2, "thud", -4)
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— కొనుగోలు కేంద్రం · తూకం చీటీ (నమూనా)</div>
 <div class="row" style="margin-top:50px;gap:60px;align-items:center">
  <div style="text-align:center" data-in="{t1}">{cnt(2300, t1, 1.0, cls="", size=200)}<div class="te0" style="font-size:50px;margin-top:10px">కిలోలు</div></div>
  <div class="big gray" style="font-size:120px" data-in="{t2-.3}">=</div>
  <div style="text-align:center" data-in="{t2}">{cnt(23, t2, .8, cls="gold", size=220)}<div class="te0" style="font-size:50px;margin-top:10px">క్వింటాళ్లు</div></div></div>
 <div class="head gray" style="font-size:44px;margin-top:50px" data-in="{t2+.6}">1 క్వింటాలు = 100 కిలోలు</div></div>''', b=S("w03"))
@sp("w05")
def _(s): pass
@sp("w06")
def _(sid):
    t = w(sid, "రెండు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— సాధారణ రకం వడ్లు · 2026–27 మద్దతు ధర</div>
 <div class="head" style="font-size:72px;margin-top:20px" data-in="{S(sid)+.3}">కేంద్రం ప్రకటించిన <span class="gold">మద్దతు ధర</span></div>
 <div style="margin-top:20px">{cnt(2441, t, 1.3, pre="₹", cls="gold", size=260)}</div>
 <div class="head" style="font-size:64px;margin-top:20px" data-in="{t+.5}">ఒక్క క్వింటాలుకి</div>
 <div class="head gray" style="font-size:40px;margin-top:20px" data-in="{t+1.2}">గత ఏడాది ₹2,369 · <span class="sage">+₹72</span></div>{src(SRC_MSP)}</div>''')
@sp("w07")
def _(sid):
    t, t2 = w(sid, "ఇరవై"), w(sid, "యాభై")
    card(sid, f'''<div class="eyebrow te" style="position:absolute;left:200px;top:120px" data-in="{S(sid)}">— 23 క్వింటాళ్లు × ₹2,441</div>
 {chit(200, 230, "సొంత పొలం", "2,300 కి", "₹56,143", S(sid) + .3)}{chit(1000, 260, "కౌలు పొలం", "2,300 కి", "₹56,143", S(sid) + .8)}
 <div class="head" style="position:absolute;left:0;right:0;top:820px;text-align:center;font-size:62px" data-in="{t2}">చెరో <span class="gold">₹56,143</span></div>''')
    sfx(t, "ding", -4); sfx(t + .5, "ding", -6)

# ---------------- SOURCE ----------------
@sp("s02")
def _(sid):
    a = S(sid); ts = [w(sid, "నల్గొండ"), w(sid, "సూర్యాపేట"), w(sid, "యాదాద్రి")]
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— ఒక అధ్యయనం · కృషి విజ్ఞాన కేంద్రాల పరిధి · తెలంగాణ</div>
 <div class="row" style="margin-top:50px;gap:26px">''' + "".join(f'<span class="pill gold" style="font-size:56px" data-in="{t}">{d}</span>' for t, d in zip(ts, ["నల్గొండ", "సూర్యాపేట", "యాదాద్రి భువనగిరి"])) + f'''</div>
 <div class="head" style="font-size:66px;margin-top:60px" data-in="{w(sid,'విడివిడిగా')}">ఎకరానికి ఏ పనికి ఎంత · <span class="gold">విడివిడిగా</span></div>{src(SRC_T)}</div>''')
    for t in ts: sfx(t, "pop", -8)
@sp("s04")
def _(sid):
    a = S(sid); ts = [w(sid, "ఖర్చులు"), w(sid, "ధర"), w(sid, "దిగుబడి"), S("s05")]
    rows = [("ఖర్చులు", "అధ్యయనం · ఏప్రిల్ 2025", "gray"), ("ధర", "మద్దతు ధర · 2026–27", "gold"), ("దిగుబడి", "23 క్వింటాళ్లు · మన ఉదాహరణ", "red")]
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— మన లెక్కలో ఏది ఎక్కడిది</div>''' + "".join(
        f'<div class="row" style="margin-top:44px;gap:40px;font-size:64px;font-weight:800" data-in="{ts[i]}" data-on="{ts[i]},{ts[i+1]}"><span style="width:300px">{l}</span><span class="{c}">{r}</span></div>'
        for i, (l, r, c) in enumerate(rows)) + '<div style="margin-top:50px" data-in="%s"><span class="pill red" style="font-size:36px">ఇది అంచనా · నిజమైన రైతు రసీదు కాదు</span></div></div>' % ts[2])

# ---------------- HARVEST ----------------
@sp("k04", "k05")
def _(sid):
    a = S(sid); t1, t2, t3 = w(sid, "కోతకి"), w(sid, "రవాణాకి"), w("k05", "యాభై")
    row = lambda l, v, t: f'<div class="row" style="margin-top:34px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t}"><span>{l}</span><span class="big red" style="font-size:100px">−₹{v}</span></div>'
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— కోత రోజు ఖర్చు</div>
 {row("కోత యంత్రం", "3,000", t1)}{row("రవాణా", "2,500", t2)}
 <div class="rule" style="margin-top:36px" data-draw="{t3-.4},.5"></div>
 <div class="row" style="margin-top:24px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t3}"><span>ఇంకా చేతిలో</span>{cnt(50643, t3, 1.1, pre="₹", frm=56143, cls="gold", size=120)}</div>{src(SRC_T)}</div>''')
    BAL.append((t3, 50643))
@sp("k09")
def _(sid):
    card(sid, f'''<div class="center"><div class="head" style="font-size:96px" data-in="{S(sid)+.2}">ధర <span class="gold">ఒకటే</span></div>
 <div class="head" style="font-size:96px;margin-top:20px" data-in="{w(sid,'డబ్బు')}">డబ్బు <span class="red">ఎప్పుడు</span> అందుతుంది?</div></div>''')

# ---------------- GREEN ----------------
@sp("g05", "g06", "g07", "g08")
def _(sid):
    a = S(sid); R = [("g05", "పశువుల ఎరువు", "4,000", "నాలుగు"), ("g06", "ఇతర ఎరువులు", "3,305", "మూడు"), ("g07", "పంట రక్షణ మందులు", "3,700", "మూడు")]
    ts = [w(x, k) for x, _, _, k in R]; tt, tb = w("g08", "పదకొండు"), w("g08", "ముప్పై")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— పచ్చని పొలం ఖర్చు</div>''' + "".join(
        f'<div class="row" style="margin-top:30px;justify-content:space-between;font-size:62px;font-weight:800" data-in="{ts[i]}" data-on="{ts[i]},{(ts+[tt])[i+1]}"><span>{l}</span><span class="big red" style="font-size:92px">−₹{v}</span></div>'
        for i, (_, l, v, _) in enumerate(R)) + f'''
 <div class="rule" style="margin-top:30px" data-draw="{tt-.3},.5"></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:58px;font-weight:800" data-in="{tt}"><span>మూడూ కలిపి</span><span class="big red" style="font-size:96px">−₹11,005</span></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:58px;font-weight:800" data-in="{tb}"><span>ఇంకా చేతిలో</span>{cnt(39638, tb, 1.1, pre="₹", frm=50643, cls="gold", size=104)}</div>{src(SRC_T)}</div>''')
    for t in ts: sfx(t, "pop", -8)
    BAL.append((tb, 39638))
@sp("g10")
def _(sid):
    t = w(sid, "కలుపు")
    add(S(sid), endof(sid), f'<div class="center"><div class="head red" style="font-size:240px" data-pop="{t}">కలుపు</div></div>', photo="weed:6", move="in", full=True)
    sfx(t, "hit", -6)
@sp("g11")
def _(sid):
    t, t2 = w(sid, "రెండు"), w(sid, "ముప్పై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— కలుపు తీయించడానికి</div>
 <div class="big red" style="font-size:200px;margin-top:20px" data-in="{t}">−₹2,500</div>
 <div class="row" style="margin-top:40px;gap:30px;font-size:60px;font-weight:800" data-in="{t2}"><span>ఇంకా చేతిలో</span>{cnt(37138, t2, 1.0, pre="₹", frm=39638, cls="gold", size=120)}</div>{src(SRC_T)}</div>''')
    BAL.append((t2, 37138))

# ---------------- PLANT ----------------
@sp("p04", "p05")
def _(sid):
    a = S(sid); R = [("విత్తనం", "900", w(sid, "విత్తనానికి")), ("నారుమడి", "1,000", w(sid, "నారుమడికి")), ("నాట్ల కూలి", "4,500", w(sid, "నాట్లకి"))]
    ts = [t for *_, t in R]; tt, tb = w("p05", "ఆరు"), w("p05", "ముప్పై")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— నారు నుంచి నాట్ల దాకా</div>''' + "".join(
        f'<div class="row" style="margin-top:30px;justify-content:space-between;font-size:62px;font-weight:800" data-in="{t}" data-on="{t},{(ts+[tt])[i+1]}"><span>{l}</span><span class="big red" style="font-size:92px">−₹{v}</span></div>'
        for i, (l, v, t) in enumerate(R)) + f'''
 <div class="rule" style="margin-top:30px" data-draw="{tt-.3},.5"></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:58px;font-weight:800" data-in="{tt}"><span>మూడూ కలిపి</span><span class="big red" style="font-size:96px">−₹6,400</span></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:58px;font-weight:800" data-in="{tb}"><span>ఇంకా చేతిలో</span>{cnt(30738, tb, 1.1, pre="₹", frm=37138, cls="gold", size=104)}</div>{src(SRC_T)}</div>''', video=vid("plant", 0))
    for t in ts: sfx(t, "pop", -8)
    BAL.append((tb, 30738))
@sp("p07")
def _(sid):
    a = S(sid)
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— కామెంట్‌లో ఒక్క అంకె</div>
 <div class="head" style="font-size:76px;margin-top:30px" data-in="{a+.2}">మీ ఊర్లో నాట్లకి <span class="gold">ఎకరానికి</span> ఎంత?</div>
 <div class="row" style="margin-top:60px;gap:60px">
  <div class="box" style="padding:40px 60px" data-in="{w(sid,'లోపైతే')}"><div class="big gold" style="font-size:150px">1</div><div class="te0" style="font-size:50px;margin-top:10px">₹5,000 లోపు</div></div>
  <div class="box" style="padding:40px 60px" data-in="{w(sid,'దాటితే')}"><div class="big red" style="font-size:150px">2</div><div class="te0" style="font-size:50px;margin-top:10px">₹5,000 పైన</div></div></div></div>''', video=vid("women", 4), full=True)
    sfx(w(sid, "లోపైతే"), "pop", -6); sfx(w(sid, "దాటితే"), "pop", -6)

# ---------------- PLOUGH ----------------
@sp("u03", "u04")
def _(sid):
    a = S(sid); t1, t2, tb = w(sid, "ఏడున్నర"), w(sid, "వెయ్యి"), w("u04", "ఇరవై")
    row = lambda l, v, t: f'<div class="row" style="margin-top:34px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t}"><span>{l}</span><span class="big red" style="font-size:100px">−₹{v}</span></div>'
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— నేల సిద్ధం</div>
 {row("దుక్కి, దమ్ము", "7,500", t1)}{row("గట్ల మరమ్మతు", "1,000", t2)}
 <div class="rule" style="margin-top:36px" data-draw="{tb-.4},.5"></div>
 <div class="row" style="margin-top:24px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{tb}"><span>ఇంకా చేతిలో</span>{cnt(22238, tb, 1.1, pre="₹", frm=30738, cls="gold", size=120)}</div>{src(SRC_T)}</div>''')
    BAL.append((tb, 22238))
@sp("u06")
def _(sid):
    t1, t2, t3 = w(sid, "తొమ్మిది"), w(sid, "ఎనిమిదిన్నర"), w(sid, "రెట్లు")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— అసలు పెద్ద ఖర్చు దొరికింది</div>
 <div class="row" style="margin-top:80px" data-in="{t1}"><div style="width:330px;font-size:58px;font-weight:800">విత్తనం</div><div class="bar" style="width:{900*900/8500:.0f}px;background:var(--gray)" data-draw="{t1},.4"></div><span class="big gray" style="font-size:84px;margin-left:24px">₹900</span></div>
 <div class="row" style="margin-top:44px" data-in="{t2}"><div style="width:330px;font-size:58px;font-weight:800">నేల సిద్ధం</div><div class="bar" style="width:900px;background:var(--red)" data-draw="{t2},1.0"></div></div>
 <div class="row" style="margin-left:330px;margin-top:14px;gap:30px"><span class="big red" style="font-size:110px" data-in="{t2+.6}">₹8,500</span><span class="big gold" style="font-size:110px" data-pop="{t3}">≈ 9×</span></div></div>''')
    sfx(t3, "hit", -5)
@sp("u07")
def _(sid):
    t1, t2 = w(sid, "పనిముట్లకి"), w(sid, "ఇతర")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— చిన్న పద్దులు</div>
 <div class="row" style="margin-top:40px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t1}"><span>పనిముట్లు</span><span class="big red" style="font-size:100px">−₹1,000</span></div>
 <div class="row" style="margin-top:34px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t2}"><span>ఇతర ఖర్చులు</span><span class="big red" style="font-size:100px">−₹1,000</span></div>{src(SRC_T)}</div>''')
    BAL.append((t2 + .6, 20238))
@sp("u08")
def _(sid):
    t = w(sid, "ముప్పై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— పట్టికలో · నీళ్లు, కరెంటు</div>
 <div class="big gold" style="font-size:300px;margin-top:10px" data-pop="{min(t, S(sid)+.6)}">₹30</div>
 <div class="head" style="font-size:60px;margin-top:10px" data-in="{t+.6}">ఒక్క పంటకి</div>{src(SRC_T)}</div>''')
    sfx(t, "pop", -4)
    BAL.append((t + .4, 20208))
@sp("u10")
def _(sid):
    t1, t2 = w(sid, "వడ్లు"), w(sid, "ముప్పై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— చీటీ తిప్పి చూస్తే</div>
 <div class="row" style="margin-top:60px;gap:120px">
  <div data-in="{S(sid)+.4}"><div class="te0" style="font-size:50px;color:var(--gray)">అమ్మిన డబ్బు</div><div class="big gold" style="font-size:150px;margin-top:10px">₹56,143</div></div>
  <div data-in="{t2}"><div class="te0" style="font-size:50px;color:var(--gray)">సాగు ఖర్చు · 15 పద్దులు</div>{cnt(35935, t2, 1.4, pre="₹", cls="red", size=150)}</div></div>{src(SRC_T)}</div>''')
    sfx(t2 + 1.4, "hit", -6)

# ---------------- OWN ----------------
@sp("o01")
def _(sid):
    t = w(sid, "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— సొంత పొలం · ఈ పంట మీద</div>
 <div class="row" style="margin-top:40px;gap:40px;font-size:80px;font-weight:800" data-in="{S(sid)+.2}"><span class="big">₹56,143</span><span class="big red">− ₹35,935</span></div>
 <div style="margin-top:30px">{cnt(20208, t, 1.3, pre="₹", cls="sage", size=260)}</div>
 <div class="head" style="font-size:60px;margin-top:10px" data-in="{t+1}">చేతిలో మిగిలింది</div></div>''')
    sfx(t + 1.2, "ding", -3)
@sp("o04")
def _(sid):
    card(sid, f'''<div class="center"><div class="head" style="font-size:84px" data-in="{S(sid)+.2}">పొలంలో అడుగు పెట్టే ముందే</div>
 <div class="head gold" style="font-size:150px;margin-top:30px" data-pop="{w(sid,'గుర్తుందా')}">గుర్తుందా?</div></div>''')
@sp("o05", "o06")
def _(sid):
    a = S(sid); t1, t2 = w(sid, "ఇరవై"), w("o06", "రెండు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— కౌలు పొలం · అదే పంట</div>
 <div class="row" style="margin-top:40px;gap:40px;font-size:90px;font-weight:800"><span class="big" data-in="{a+.2}">₹20,208</span><span class="big red" data-in="{t1}">− ₹20,000 కౌలు</span></div>
 <div style="margin-top:50px" data-pop="{t2}"><span class="big gold" style="font-size:380px">₹208</span></div></div>''', b=S("o07"))
    sfx(t2, "hit", 0)
@sp("o09")
def _(sid):
    add(S(sid), endof(sid), lt(("ఈ లెక్క కొత్తగా అనిపిస్తే", S(sid) + .2), head("కౌలుకి పొలం చూస్తున్న <span class='gold'>మీ వాళ్లకి</span> పంపండి", S(sid) + .5, 70)) + like(S(sid) + .3), photo="grain:1", move="r")

# ---------------- OWNER ----------------
@sp("r02")
def _(sid):
    t = w(sid, "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— పంట మొదలయ్యే ముందు ఒకరు వచ్చారు</div>
 <div class="head" style="font-size:96px;margin-top:40px" data-in="{S(sid)+.4}">"పొలం నాకివ్వండి</div>
 <div class="head" style="font-size:96px;margin-top:10px" data-in="{t}">ఈ పంటకి <span class="gold">₹20,000</span> ఇస్తా"</div></div>''')
@sp("r04")
def _(sid):
    t1, t2 = w(sid, "సాగు"), w(sid, "కౌలుకిచ్చి")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— ఒక భూమి · రెండు దారులు</div>
 <div style="margin-top:60px" data-in="{t1}"><div class="te0" style="font-size:52px">మీరే సాగు చేస్తే</div><div class="row" style="margin-top:14px"><div class="bar" style="width:1010px;background:var(--sage)" data-draw="{t1},.8"></div><span class="big sage" style="font-size:80px">₹20,208</span></div></div>
 <div style="margin-top:50px" data-in="{t2}"><div class="te0" style="font-size:52px">కౌలుకిచ్చి ఇంట్లో కూర్చుంటే</div><div class="row" style="margin-top:14px"><div class="bar" style="width:1000px;background:var(--gold)" data-draw="{t2},.8"></div><span class="big gold" style="font-size:80px">₹20,000</span></div></div></div>''')
@sp("r05", "r06")
def _(sid):
    a = S(sid); t = w("r06", "రెండు")
    card(sid, f'''<div class="center"><div class="head" style="font-size:64px" data-in="{a+.2}">డబ్బు పెట్టి · పని చేసి · <span class="red">భయం</span> పెట్టుకున్నందుకు</div>
 <div class="head" style="font-size:64px;margin-top:20px" data-in="{w(sid,'అదనంగా')}">అదనంగా వచ్చింది</div>
 <div style="margin-top:40px" data-pop="{t}"><span class="big gold" style="font-size:340px">₹208</span></div></div>''', b=S("r07"))
    sfx(t, "hit", -3)
@sp("r08")
def _(sid):
    a = S(sid)
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— మీరైతే? కామెంట్‌లో చెప్పండి</div>
 <div class="row" style="margin-top:60px;gap:60px">
  <div class="box" style="padding:40px 60px" data-in="{w(sid,'కౌలుకిస్తారా')}"><div class="big gold" style="font-size:150px">1</div><div class="te0" style="font-size:52px;margin-top:10px">కౌలుకిస్తా</div></div>
  <div class="box" style="padding:40px 60px" data-in="{w(sid,'సాగు')}"><div class="big sage" style="font-size:150px">2</div><div class="te0" style="font-size:52px;margin-top:10px">నేనే సాగు చేస్తా</div></div></div></div>''', video=vid("dusk", 0), full=True)
    sfx(w(sid, "కౌలుకిస్తారా"), "pop", -6); sfx(w(sid, "సాగు"), "pop", -6)

# ---------------- SWING ----------------
@sp("q02", "q03", "q04")
def _(sid):
    a = S(sid); t25, t22, tl = w("q02", "ఐదు"), w("q03", "తగ్గితే"), w("q04", "రెండు")
    row = lambda q, v, c, t, on: (f'<div class="row" style="margin-top:34px;justify-content:space-between;font-size:64px;font-weight:800" data-in="{t}" data-on="{on}">'
                                  f'<span><span class="big" style="font-size:96px">{q}</span> క్వింటాళ్లు</span><span class="big {c}" style="font-size:104px">{v}</span></div>')
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— కౌలు కట్టాక మిగిలేది · మిగతావి అలాగే</div>
 {row(25, "+₹5,090", "sage", w("q02","రెండు"), f"{t25},{t22}")}{row(23, "₹208", "gold", a+.2, f"{a+.2},{w('q02','రెండు')}")}{row(22, "−₹2,233", "red", t22, f"{tl},{E('q04')+5}")}
 <div class="pill red" style="font-size:38px;margin-top:40px" data-in="{tl+.5}">ఇంట్లోంచి పెట్టాలి</div></div>''', b=S("q05"))
    sfx(t25, "ding", -5); sfx(tl, "hit", -5)
@sp("q05", "q06")
def _(sid):
    a = S(sid); t1, t2 = w(sid, "ముప్పై"), w("q06", "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— అధ్యయనంలో దిగుబడి</div>
 <div class="head" style="font-size:110px;margin-top:30px" data-in="{min(t1, a+.6)}"><span class="gold">32</span> క్వింటాళ్లు</div>
 <div class="head gray" style="font-size:48px;margin-top:20px" data-in="{S('q06')}">32 × ₹2,441 − ₹35,935 − ₹20,000 కౌలు</div>
 <div style="margin-top:30px">{cnt(22177, t2, 1.2, pre="+₹", cls="sage", size=200)}</div>{src("TIJER · APRIL 2025 · TABLE 3 · 32 Q/ACRE")}</div>''', b=S("q07"))
@sp("q09", "q10", "q11")
def _(sid):
    a = S(sid); t1, t2 = w(sid, "ఆరు"), w("q11", "వెయ్యి")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— ఒక్క పద్దు మారింది · పంట, ధర అలాగే</div>
 <div class="row" style="margin-top:40px;gap:60px;font-size:120px;font-weight:800">
  <span class="head" style="font-size:72px">నాట్లు</span><span class="big strike" style="font-size:130px">₹4,500<i data-draw="{t1},.5"></i></span><span class="big gold" style="font-size:130px" data-in="{t1+.3}">₹6,000</span></div>
 <div class="head" style="font-size:52px;margin-top:40px" data-in="{S('q10')}">పంట తగ్గలేదు · ధర తగ్గలేదు</div>
 <div style="margin-top:30px" data-pop="{t2}"><span class="big red" style="font-size:220px">−₹1,292</span></div>
 <div class="head red" style="font-size:56px" data-in="{t2+1}">23 క్వింటాళ్లకే నష్టం</div></div>''', b=E("q11") + .2)
    sfx(t2 + .6, "hit", 0)

# ---------------- RENT ----------------
@sp("n02")
def _(sid):
    card(sid, f'''<div class="center"><div class="head" style="font-size:84px" data-in="{S(sid)+.2}">"<span class="gold">₹20,000</span> ఇస్తావా?"</div>
 <div class="head" style="font-size:84px;margin-top:40px" data-in="{w(sid,'ఈసారి')}">ఈసారి <span class="sage">మన లెక్క</span> చెప్దాం</div></div>''')
@sp("n04", "n05", "n07", "n08", "n09")
def _(sid):
    a = S(sid); t1, t2, t3, t4, t5 = w(sid, "అరవై"), w("n05", "పాతిక"), S("n07"), w("n08", "పదిహేను"), w("n09", "పది")
    row = lambda l, v, c, t: f'<div class="row" style="margin-top:22px;justify-content:space-between;font-size:56px;font-weight:800" data-in="{t}"><span>{l}</span><span class="big {c}" style="font-size:84px">{v}</span></div>'
    card(sid, f'''<div style="{BOX};top:200px"><div class="eyebrow te" data-in="{a}">— కౌలుకి ఎంత ఇవ్వొచ్చు? · 25 క్వింటాళ్లు (అంచనా)</div>
 {row("25 × ₹2,441", "₹61,025", "gold", min(t1, a+.5))}{row("సాగు ఖర్చు", "−₹35,935", "red", t2)}{row("ఇంటికి కనీసం", "−₹10,000", "red", t3)}
 <div class="rule" style="margin-top:26px" data-draw="{t4-.4},.5"></div>
 <div class="row" style="margin-top:18px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t4}"><span>కౌలుకి మిగిలేది</span>{cnt(15090, t4, 1.1, pre="₹", cls="sage", size=120)}</div>
 <div class="row" style="margin-top:22px;justify-content:space-between;font-size:50px;font-weight:800" data-in="{t5}"><span class="gray">23 క్వింటాళ్లే వస్తే</span><span class="big gold" style="font-size:90px">₹10,208</span></div></div>''', a=S("n04"), b=E("n09") + .2)
    sfx(t4, "ding", -3)
@sp("n06")
def _(s): pass
@sp("n10")
def _(sid):
    t1, t2 = w(sid, "ఇరవై"), w(sid, "పది")
    card(sid, f'''<div class="center"><div class="row" style="gap:100px">
  <div data-in="{t1}"><div class="te0" style="font-size:54px;color:var(--gray)">అడిగింది</div><div class="big red strike" style="font-size:170px">₹20,000<i data-draw="{t2},.5"></i></div></div>
  <div data-in="{t2}"><div class="te0" style="font-size:54px;color:var(--gray)">లెక్క చెప్పేది</div><div class="big sage" style="font-size:170px">₹10–15 వేలు</div></div></div></div>''')
    sfx(t2, "hit", -4)
@sp("n14")
def _(sid):
    add(S(sid), endof(sid), lt(("కౌలుకి పొలం తీసుకునే ముందు", S(sid) + .2), head("ఈ లెక్క <span class='gold'>మీ వాళ్లకి షేర్</span> చేయండి", S(sid) + .5, 76)), photo="village:1", move="in")

# ---------------- END ----------------
@sp("e03")
def _(sid):
    t1, t2 = w(sid, "తూకం"), w(sid, "ఖర్చుల")
    card(sid, f'''<div class="center"><div class="head" style="font-size:80px" data-in="{t1}"><span class="strike">తూకం చీటీ మీద<i data-draw="{t2-.2},.5"></i></span></div>
 <div class="head gold" style="font-size:110px;margin-top:40px" data-in="{t2}">ఖర్చుల పుస్తకంలో</div></div>''', video=vid("ledger", 2), full=True)
@sp("e04")
def _(sid):
    a = S(sid); ts = [w(sid, "జిల్లా"), w(sid, "క్వింటాళ్లు"), w(sid, "కౌలు")]
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{a}">— కామెంట్‌లో రాయండి</div>
 <div class="row" style="margin-top:60px;gap:30px">''' + "".join(f'<span class="pill gold" style="font-size:64px" data-in="{t}">{x}</span>' for t, x in zip(ts, ["మీ జిల్లా", "ఎకరానికి క్వింటాళ్లు", "కౌలు ఎంత"])) + f'''</div>
 <div class="head" style="font-size:56px;margin-top:60px" data-in="{S('e04')+3}">మీ లెక్కలతోనే <span class="gold">మళ్లీ చూపిస్తాం</span></div></div>''', photo="paddyfield:1", full=True)
    for t in ts: sfx(t, "pop", -6)
@sp("e06")
def _(sid):
    add(S(sid), endof(sid), lt(("పంట · పశువు · ప్రతి పల్లె పని", S(sid) + .2), head("అసలు లెక్క కోసం <span class='gold'>సబ్‌స్క్రైబ్</span>", S(sid) + .4, 84)) + sub(S(sid) + .3), video=vid("drone", 6))

# ---------- build ----------
BAL = [(None, 56143)]
chap_first = {}
for l in SCR: chap_first.setdefault(l["scene"], l["id"])
prev = None
for i, l in enumerate(SCR):
    sid = l["id"]
    for sc, n, title in CH:
        if chap_first.get(sc) == sid and prev:
            a0, a1 = chap_bounds(prev, sid); chapter(a0, a1, n, title)
    prev = sid
    if sid in SPECIAL: SPECIAL[sid](sid); continue
    if sid not in F: print("NO VISUAL", sid); continue
    k, eb, hd = F[sid]; t = S(sid) + .25
    body = head(hd, t + .15, 84 if len(re.sub("<[^>]+>", "", hd)) < 26 else 64) if hd else ""
    add(S(sid), endof(sid), lt((eb, t), body) if (eb or hd) else "", **media(k, i))
    if "₹" in hd: sfx(t + .15, "pop", -10)
sfx(S("h04") + .1, "whoosh", -8); sfx(S("h06") + .2, "hit", -8)

import re as _re
EARLY = [S(x) for x in ("k04", "g05", "p04", "u03", "u07")]
for _s in SC:
    if _s.get("cls") != "dark" and not _s.get("video"): continue
    if not any(abs(_s["start"] - e) < .05 for e in EARLY): continue
    _k = [0]
    def _rep(m):
        if "ఇంకా చేతిలో" in m.group(0) or "కలిపి" in m.group(0): return m.group(0)
        t = float(m.group(2)); nt = min(t, _s["start"] + 0.35 + 0.3 * _k[0]); _k[0] += 1
        return m.group(1) + f'data-in="{nt:.3f}"' + m.group(3)
    _s["html"] = _re.sub(r'(<div class="row"[^>]*?)data-in="([0-9.]+)"([^>]*>(?:(?!<div class="row").)*)', _rep, _s["html"])
# running ledger HUD through the money chapters (k01 .. u10)
ev = sorted([e for e in BAL if e[0] is not None])
H0, H1 = S("k01"), E("u10") + .2
SC.sort(key=lambda s: s["start"])
for a, b in zip(SC, SC[1:]):
    if b["start"] > a["end"] and b["cls"] != "paper": a["end"] = b["start"]
for s in SC:
    if s["cls"] == "paper" or s["start"] < H0 - .01 or s["start"] >= H1: continue
    bal = 56143
    for t, v in ev:
        if t < s["start"]: bal = v
    inside = [(t, v) for t, v in ev if s["start"] <= t < s["end"]]
    s["html"] += hud(bal, inside[0][1], inside[0][0], "చేతిలో మిగిలింది") if inside else hud(bal, bal, 0, "చేతిలో మిగిలింది")
POOL = ["transplant:4","grain:4","bund:1","paddyfield:6","grain:1","village:0","paddyfield:9","transplant:4"]
extra = []; pi = 0
for sc in SC:
    v = sc.get("video")
    if not v: continue
    d = sc["end"] - sc["start"]; avail = v["n"] / 30 - v["off"] - .05
    if d <= avail: continue
    r = min(1.8, d / avail); f2 = 30 / r; v["off"] = round(v["off"] * 30 / f2, 3); v["fps"] = round(f2, 3)
    play = avail * r
    if play < d - .05:
        cut = round(sc["start"] + play, 3)
        extra.append(dict(start=cut, end=sc["end"], html=sc["html"], photo=ph(POOL[pi % len(POOL)]), video=None, move=MOVES[pi % 4], cls=sc["cls"], xf=0, full=sc["full"])); pi += 1
        sc["end"] = cut
SC += extra; SC.sort(key=lambda s: s["start"])
os.makedirs(f"{EP}/graphics", exist_ok=True)
json.dump(SC, open(f"{EP}/graphics/scenes.json", "w"), ensure_ascii=False, indent=1)
json.dump(sorted(SFX, key=lambda x: x["t"]), open(f"{EP}/graphics/sfx.json", "w"), ensure_ascii=False, indent=1)
print(len(SC), "scenes", len(SFX), "sfx", "end", SC[-1]["end"])
lens = [(round(s["end"] - s["start"], 1), round(s["start"], 1)) for s in SC]
print("longest", sorted(lens)[-8:])
