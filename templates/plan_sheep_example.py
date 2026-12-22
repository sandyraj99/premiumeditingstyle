# 100 sheep flock edit plan -> graphics/scenes.json + sfx.json
import os, re
EP = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{EP}/plan_head.py").read().replace('EP = os.path.dirname(os.path.abspath(__file__))', f'EP = "{EP}"'))
SCR = json.load(open(f"{EP}/script.json")); ORD = [l["id"] for l in SCR]; LN = {l["id"]: l for l in SCR}
nxt = lambda sid: ORD[ORD.index(sid) + 1] if ORD.index(sid) + 1 < len(ORD) else None
def endof(sid):
    n = nxt(sid); return S(n) if n and LN[n]["scene"] == LN[sid]["scene"] else E(sid) + 0.2

CH = [("clear",1,"ముందు ఒక్క మాట"),("why",2,"మేకకీ గొర్రెకీ తేడా"),("invest",3,"పెట్టుబడి"),("day",4,"మంద వెంట ఒక రోజు"),
      ("truth",5,"ఎవరూ చెప్పని నిజం"),("count",6,"అసలు లెక్క"),("kanta",7,"ఆ ఒక్క ప్రశ్న"),("risk",8,"ఒక్క పిడుగు"),("small",9,"మీ వెర్షన్"),("verdict",10,"మా తీర్పు")]
# footage per sentence (v:clip[@offset] or photo key); None = dark card
F = {
 "h01":"v:walk","h02":"v:graze","h03":"v:walk@4","h04":"v:market","h05":"v:feel","h06":"v:market@5","h07":"v:scale","h08":"market:4","h09":"v:walk@6.5",
 "c01":"goat:1","c02":"goat:3","c03":"lamb:4","c04":"lamb:3","c09":"market:4","c10":"v:sling","c11":"flock:2",
 "w01":"v:walk@2","w05":"goat:1","w06":"lamb:3","w07":"shepherd:2","w08":"flock:5","w09":"v:graze@1",
 "i01":"v:market@2","i02":"flock:2","i05":"flock:5","i06":"v:walk@7.5","i09":"goat:3","i10":"v:walk@3",
 "d01":"v:walk@1","d02":"shepherd:3","d03":"field:2","d04":"field:5","d05":"field:5","d09":"v:walk@5","d10":"shepherd:2","d13":"v:graze@2",
 "d14":"dry:0","d15":"shepherd:3","d17":"lamb:4","d18":"flock:2","d20":"v:rest","d21":"v:rest@1.5","d22":"v:walk@7","d24":"flock:5","d25":"v:walk@7.5",
 "t02":"lamb:4","t03":"flock:2","t07":"flock:5",
 "r07":"lamb:3","r09":"v:market@6","r10":"v:feel@1.5",
 "o01":"v:walk@8","o02":"shepherd:2","o05":"v:walk@7.5",
 "q01":"v:market@1","q03":"market:4","q04":"v:feel","q05":"v:market@7","q10":"v:scale","q11":"v:sling","q12":"v:market@3","q14":"v:sling@1","q16":"v:market@4","q17":"lamb:4","q18":"lamb:3",
 "k01":"storm:1","k02":"field:2","k03":"storm:4","k06":"storm:1","k09":"v:graze@1","k10":"lamb:3","k14":"flock:5",
 "v01":"v:graze@0.5","v02":"goat:1","v04":"shepherd:3","v07":"lamb:4","v08":"v:walk@2.5",
 "f01":"v:walk@0.5","f02":"flock:5","f03":"v:graze@1","f09":"v:market@8","f10":"v:scale@1","f11":"v:walk@6",
}
MOVES = ["in","r","out","l"]
def media(k, i):
    if k.startswith("v:"):
        n, _, off = k[2:].partition("@"); return dict(video=vid(n, float(off or 0)))
    return dict(photo=k, move=MOVES[i % 4])
NUM = re.compile(r"₹\s?([\d,]+)")
def te(s):  # gold-highlight digits/₹ numbers in a headline
    return re.sub(r"(₹?[\d][\d,.]*%?)", r'<span class="gold">\1</span>', s)

# ---------- special dark cards ----------
def card(sid, html, a=None, b=None):
    srcs = re.findall(r'<div class="src">.*?</div>', html); html = re.sub(r'<div class="src">.*?</div>', '', html) + "".join(srcs)
    add(a if a is not None else S(sid), b if b is not None else endof(sid), html, cls="dark", xf=0.2)
SPECIAL = {}
def sp(sid):
    def deco(fn): SPECIAL[sid] = fn; return fn
    return deco
@sp("c05")
def _(sid):
    t = w(sid, "తొమ్మిది"); t0 = w(sid, "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— ఒకే గొర్రె పిల్ల · రెండు కిలోలు</div>
 <div class="row" style="margin-top:60px;gap:80px;align-items:center">
  <div style="text-align:center" data-in="{t0}"><div class="big" style="font-size:170px">20 కిలో</div><div class="te0" style="font-size:46px">బతికిన బరువు</div></div>
  <div class="big gray" style="font-size:120px" data-in="{t0+.6}">→</div>
  <div style="text-align:center" data-in="{t}"><div class="big gold" style="font-size:170px">9.2 కిలో</div><div class="te0" style="font-size:46px">మాంసం (46%)</div></div></div>
 <div style="margin-top:50px;font-size:44px;font-weight:700" class="gray" data-in="{t+.8}">మిగతాది: తల · కాళ్లు · చర్మం · పొట్ట</div>{src("ICAR అధ్యయనాలు · డ్రెస్సింగ్ 46%")}</div>''', b=S("c07"))
    sfx(t, "pop", -5)
@sp("c06")
def _(sid): pass
@sp("c07")
def _(sid):
    t = w("c08", "నాలుగు"); t2 = w("c08", "ఎనిమిది")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— 1 కిలో మాంసం = 2.17 కిలో బతికిన గొర్రె</div>
 <div class="row" style="margin-top:70px;gap:70px;align-items:center">
  <div style="text-align:center" data-in="{t}"><div class="te0" style="font-size:46px">బతికిన కిలో</div><div class="big" style="font-size:180px">₹400</div></div>
  <div class="big gray" style="font-size:120px" data-in="{t+.5}">=</div>
  <div style="text-align:center" data-in="{t2}"><div class="te0" style="font-size:46px">మాంసం కిలో</div>{cnt(870, t2, 1.0, pre="₹", cls="gold", size=180)}</div></div>
 <div class="head" style="font-size:60px;margin-top:50px" data-in="{w('c09','మార్కెట్')}">మార్కెట్‌లో మటన్ <span class="gold">₹805–1,000</span></div>{src("TODAYPRICERATES · హైదరాబాద్ · డిసెంబర్ 2026")}</div>''', b=S("c10"))
@sp("c08")
def _(s): pass
@sp("c09")
def _(s): pass
@sp("c13")
def _(sid):
    t = w(sid, "పన్నెండుతో")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S("c11")}">— రెండోది · ఇది జీతం కాదు</div>
 <div class="row" style="margin-top:60px;gap:18px">''' + "".join(
    f'<div style="width:96px;height:120px;border-radius:12px;background:{"var(--gold)" if m in (0,4,9) else "#2a2622"};display:flex;align-items:center;justify-content:center;font-family:Inter;font-weight:800;font-size:36px;color:{"#1b1714" if m in (0,4,9) else "var(--gray)"}" data-in="{S("c11")+.3+.08*m}">{"₹" if m in (0,4,9) else m+1}</div>' for m in range(12)) + f'''</div>
 <div style="margin-top:40px;font-size:48px;font-weight:800" data-in="{w(sid,'అమ్మినప్పుడే')}">డబ్బు వచ్చేది <span class="gold">పండగలప్పుడు అమ్మినప్పుడే</span></div>
 <div style="margin-top:40px" data-in="{t}"><span class="pill gold" style="font-size:42px">"నెలకు" = ఏడాది లాభం ÷ 12</span></div></div>''', a=S("c11"))
@sp("c11")
def _(s): pass
@sp("c12")
def _(s): pass
@sp("w02")
def _(sid):
    t1, t2 = w(sid, "మేకల"), w(sid, "నాలుగు")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— తెలంగాణ · పశుగణన 2019</div>
 <div class="row" style="margin-top:70px" data-in="{t1}"><div style="width:300px;font-size:56px;font-weight:800">మేకలు</div><div class="bar" style="width:{1050*4.94/19.06:.0f}px;background:var(--gray)" data-draw="{t1},.6"></div><span class="big gray" style="font-size:70px;margin-left:20px">49 లక్షలు</span></div>
 <div class="row" style="margin-top:40px" data-in="{t2}"><div style="width:300px;font-size:56px;font-weight:800">గొర్రెలు</div><div class="bar" style="width:1050px;background:var(--gold)" data-draw="{t2},1.0"></div></div>
 <div class="big gold" style="font-size:100px;margin-left:300px;margin-top:10px" data-in="{t2+.9}">1.91 కోట్లు · 4×</div>{src("PIB · 20th LIVESTOCK CENSUS")}</div>''', b=S("w03"))
@sp("w03")
def _(sid):
    t = w(sid, "సగం")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— భారతదేశంలో గొర్రెలు · 7.43 కోట్లు</div>
 <div style="margin-top:20px">{cnt(49, t, 1.2, suf="%", cls="gold", size=300)}</div>
 <div class="head" style="font-size:70px" data-in="{t+.4}">తెలంగాణ + ఆంధ్రప్రదేశ్‌లోనే</div>{src("MANAGE · ICAR-CSWRI · 2019")}</div>''')
    sfx(t + 1.2, "hit", -6)
@sp("i08")
def _(sid):
    t = w(sid, "పదకొండు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S("i07")}">— మొత్తం పెట్టుబడి</div>
 <div class="row" style="margin-top:30px;gap:30px;font-size:44px;font-weight:700" class="gray" data-in="{S("i07")+.2}"><span>గొర్రెలు ₹10,00,000</span><span>+ పొట్టేళ్లు ₹60,000</span><span>+ వల, మందులు, లారీ ₹35,000</span></div>
 <div style="margin-top:30px">{cnt(1095000, t, 1.2, pre="₹", cls="gold", size=220)}</div>
 <div class="head red" style="font-size:60px;margin-top:40px" data-in="{S("i10")}">అసలు పెద్ద ఖర్చు ఇంకా రాలేదు…</div></div>''' + hud(0, -1095000, t, "పెట్టుబడి"), a=S("i07"), b=S("i09"))
    sfx(S("i10"), "hit", -6)
@sp("i07")
def _(s): pass
@sp("d06")
def _(sid):
    t = w(sid, "రూపాయిన్నర"); t2 = w("d08", "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— రైతు కాపరికి ఇచ్చేది · మంద పెట్టినందుకు</div>
 <div class="head" style="font-size:96px;margin-top:40px" data-in="{t}"><span class="gold">₹1.5–2</span> / గొర్రె / రాత్రి</div>
 <div class="head" style="font-size:56px;margin-top:20px" data-in="{w(sid,'బియ్యం')}">+ బియ్యం</div>
 <div class="row" style="margin-top:50px;gap:30px;font-size:50px;font-weight:700" data-in="{S("d08")}"><span>~107 రాత్రులు × 104 గొర్రెలు =</span>{cnt(19474, t2, 1.0, pre="₹", cls="sage", size=110)}</div>
 {src("TELANGANA SHEEP PENNING STUDY")}</div>''' + hud(0, 19474, t2, "ఏడాది ఆదాయం"), b=S("d09"))
@sp("d07")
def _(s): pass
@sp("d08")
def _(s): pass
@sp("d23")
def _(sid):
    t1, t2 = w(sid, "ఎనభై"), w(sid, "పదకొండు")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— ఒక్కో గొర్రెకు · ఏడాదికి · ఏపీ అధ్యయనం 2023</div>
 <div class="row" style="margin-top:70px" data-in="{t1}"><div style="width:260px;font-size:56px;font-weight:800">మేత</div><div class="bar" style="width:{1000*82/1192:.0f}px;background:var(--gray)" data-draw="{t1},.4"></div><span class="big gray" style="font-size:80px;margin-left:20px">₹82</span></div>
 <div class="row" style="margin-top:40px" data-in="{t2}"><div style="width:260px;font-size:56px;font-weight:800">కూలీ</div><div class="bar" style="width:1000px;background:var(--red)" data-draw="{t2},1.1"></div></div>
 <div class="row" style="margin-left:260px;margin-top:10px;gap:30px">{cnt(1192, t2, 1.1, pre="₹", cls="red", size=110)}<span class="head" style="font-size:56px" data-in="{t2+1.2}">= 14 రెట్లు</span></div>
 {src("PRODUCTION PRACTICES OF SHEEP FARMERS · 60 FARMERS · PRAKASAM, SRIKAKULAM, ANANTAPUR")}</div>''')
    sfx(t2 + 1.2, "hit", -6)
@sp("t05")
def _(sid):
    a = S("t03")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— కొన్న రోజు నుంచి మొదటి అమ్మకం దాకా</div>
 <div class="row" style="margin-top:80px;gap:0">
  <div class="bar" style="width:520px;background:var(--gray)" data-draw="{w('t03','ఐదు')},.8"></div><div class="bar" style="width:730px;background:var(--gold)" data-draw="{w('t04','ఏడు')},1.0"></div></div>
 <div class="row" style="margin-top:20px;gap:0;font-size:46px;font-weight:800"><div style="width:520px" data-in="{w('t03','ఐదు')}">చూడి · 5 నెలలు</div><div style="width:730px" data-in="{w('t04','ఏడు')}">పిల్ల పెరగడానికి · 7 నెలలు</div></div>
 <div class="big red" style="font-size:150px;margin-top:50px" data-pop="{w(sid,'ఏడాది')}">12 నెలలు · ₹0</div>
 <div style="font-size:46px;font-weight:700;margin-top:20px" data-in="{S('t06')}">ఖర్చు మాత్రం రోజూ · పెంట డబ్బులు తప్ప</div></div>''', a=a, b=S("t07"))
    sfx(w(sid, "ఏడాది"), "hit", -4)
for x in ("t03","t04","t06"): SPECIAL[x] = lambda s: None
# ---- count chapter: funnel + ledger
@sp("r03")
def _(sid):
    ts = [w("r03","ఎనభై"), w("r04","డెబ్బై"), w("r05","పదిహేడు"), w("r06","యాభై")]
    rows = [("పుట్టేవి", "82", "", ts[0]), ("చనిపోయేవి", "−10", "red", w("r04","పది")), ("మందకు ఉంచేవి", "−17", "red", ts[2]), ("అమ్మకానికి", "55", "gold", ts[3])]
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— 100 ఆడ గొర్రెలు · ఒక ఏడాది</div>''' + "".join(
      f'<div class="row" style="margin-top:34px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t}"><span>{l}</span><span class="big {c}" style="font-size:100px">{v}</span></div>' for l, v, c, t in rows)
      + src("TELANGANA FIELD STUDY · 81% ఈత · మరణాలు, మార్పు: అంచనా") + "</div>", b=S("r07"))
    for _, _, _, t in rows: sfx(t, "pop", -8)
for x in ("r04","r05","r06"): SPECIAL[x] = lambda s: None
@sp("r08")
def _(sid):
    t1, t2 = w(sid, "ఎనిమిది"), w("r09", "ఆరు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— 20 కిలో × ₹400</div>
 <div class="head" style="font-size:150px;margin-top:30px" data-in="{t1}"><span class="strike">₹8,000<i data-draw="{t2},.5"></i></span></div>
 <div style="margin-top:10px" data-in="{t2}">{cnt(6800, t2, .9, pre="₹", frm=8000, cls="red", size=200)}</div>
 <div class="pill red" style="font-size:40px;margin-top:20px" data-in="{t2+.6}">సంతలో చేతికి · అంచనా</div>
 <div class="head gold" style="font-size:70px;margin-top:40px" data-in="{S('r10')}">₹1,200 ఎక్కడికి?</div></div>''', b=S("r11"))
    sfx(t2, "hit", -6)
for x in ("r09","r10"): SPECIAL[x] = lambda s: None
@sp("r11")
def _(sid):
    a = S(sid); t1, t2, t3, t4 = w(sid,"మూడు"), w("r12","ఎనభై"), w("r13","ఇరవై"), w("r14","నాలుగు")
    row = lambda l, v, t, c="sage": f'<div class="row" style="margin-top:30px;justify-content:space-between;font-size:54px;font-weight:800" data-in="{t}"><span>{l}</span><span class="big {c}" style="font-size:90px">{v}</span></div>'
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{a}">— ఏడాది ఆదాయం</div>
 {row("55 పిల్లలు × ₹6,800", "₹3,74,000", t1)}{row("12 ముసలి గొర్రెలు × ₹7,000", "₹84,000", t2)}{row("మంద పెట్టినందుకు", "₹19,474", t3)}
 <div class="rule" style="margin-top:30px" data-draw="{t4-.3},.5"></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t4}"><span>మొత్తం</span>{cnt(477474, t4, 1.1, pre="₹", cls="gold", size=120)}</div></div>''' + hud(0, 477474, t4, "ఏడాది ఆదాయం"), b=S("r15"))
for x in ("r12","r13","r14"): SPECIAL[x] = lambda s: None
@sp("r15")
def _(sid):
    t, t2 = w(sid, "అరవై"), w("r17", "నాలుగు")
    items = [("మేత","31,000"),("మందులు","12,000"),("బీమా","1,352"),("పొట్టేళ్లు","6,000"),("సంత","10,050"),("ఇతర","6,000")]
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— ఏడాది ఖర్చులు (అంచనా)</div>
 <div class="row" style="margin-top:40px;gap:22px;flex-wrap:wrap;width:1500px">''' + "".join(f'<span class="pill red" style="font-size:38px" data-in="{S(sid)+.5+.35*i}">{a} ₹{b}</span>' for i, (a, b) in enumerate(items)) + f'''</div>
 <div class="row" style="margin-top:40px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t}"><span>ఖర్చు</span><span class="big red" style="font-size:100px">−₹66,402</span></div>
 <div class="rule" style="margin-top:30px" data-draw="{t2-.3},.5"></div>
 <div class="row" style="margin-top:20px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t2}"><span>చేతికి · ఏడాదికి</span>{cnt(411072, t2, 1.1, pre="₹", cls="gold", size=120)}</div></div>''' + hud(477474, 411072, t, "ఏడాది ఆదాయం"), b=S("r18"))
for x in ("r16","r17"): SPECIAL[x] = lambda s: None
@sp("r18")
def _(sid):
    t, t2 = w(sid, "ముప్పై"), w("r19", "లక్ష")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— ₹4,11,072 ÷ 12 · నెలకు సగటు</div>
 <div style="margin-top:20px">{cnt(34256, t, 1.3, pre="₹", cls="gold", size=260)}</div>
 <div class="head" style="font-size:80px;margin-top:30px" data-in="{t2}"><span class="strike">₹1,00,000<i data-draw="{w('r19','కాదు')},.5"></i></span> &nbsp;కాదు</div></div>''', b=S("r20"))
    sfx(w("r19", "కాదు"), "hit", -4)
SPECIAL["r19"] = lambda s: None
@sp("r20")
def _(sid):
    add(S(sid), endof(sid), lt(("మా లెక్క", S(sid)), head("ఉపయోగపడితే <span class='gold'>సబ్‌స్క్రైబ్</span>", S(sid) + .3, 74)) + sub(S(sid) + .2), video=vid("walk", 3.5))
@sp("o03")
def _(sid):
    t, t2 = w(sid, "పద్నాలుగు"), w("o04", "ఇరవై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— జీతగాడిని పెట్టుకుంటే</div>
 <div class="row" style="margin-top:50px;gap:40px;font-size:70px;font-weight:800" data-in="{t}"><span>₹34,256</span><span class="red">− ₹14,000</span></div>
 <div style="margin-top:20px">{cnt(20256, t2, 1.0, pre="₹", frm=34256, cls="gold", size=220)}</div>
 {src("కనీస వేతనం · గ్రామీణ · తెలంగాణ జీవో 6 · జూన్ 2026")}</div>''', b=S("o05"))
SPECIAL["o04"] = lambda s: None
@sp("q02")
def _(sid):
    card(sid, f'''<div class="center"><div class="row" style="gap:80px;font-size:160px;font-weight:800" data-in="{S(sid)}"><span class="big">₹8,000</span><span class="big gray">vs</span><span class="big red" data-in="{w(sid,'ఆరు')}">₹6,800</span></div>
 <div class="head gold" style="font-size:90px;margin-top:40px" data-in="{w(sid,'ఎందుకు')}">ఎందుకు?</div></div>''')
@sp("q06")
def _(sid):
    add(S(sid), endof(sid), lt(("రెండు అధ్యయనాలు · ఒకటే మాట", S(sid)), head('బరువు = <span class="red">కంటి అంచనా</span>', S(sid) + .2, 96)
        + pill("హైదరాబాద్ సంతల అధ్యయనం · తిరుపతి 2025: 240 వ్యాపారులు", S(sid) + .6, "gold"), "KRISHIKOSH THESIS · INT. J. AGRI EXTENSION 2025"), video=vid("feel", 1.0))
@sp("q07")
def _(sid):
    t, t2, t3 = w(sid, "మూడు"), w("q08", "అరవై"), w("q09", "ఖర్చు")
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— కంటి అంచనాలో 3 కిలోలు తక్కువ (ఉదాహరణ)</div>
 <div class="row" style="margin-top:50px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t}"><span>3 కిలో × ₹400</span><span class="big red" style="font-size:100px">−₹1,200</span></div>
 <div class="row" style="margin-top:30px;justify-content:space-between;font-size:60px;font-weight:800" data-in="{t2}"><span>× 55 పిల్లలు</span>{cnt(66000, t2, 1.0, pre="−₹", cls="red", size=110)}</div>
 <div class="rule" style="margin-top:40px" data-draw="{t3-.3},.5"></div>
 <div class="head" style="font-size:52px;margin-top:30px;white-space:nowrap" data-in="{t3}">ఏడాది ఖర్చు మొత్తం <span class="gold">₹66,402</span> ≈ పోయేది <span class="red">₹66,000</span></div></div>''', b=S("q10"))
    sfx(t3 + .3, "hit", -4)
for x in ("q08","q09"): SPECIAL[x] = lambda s: None
@sp("q13")
def _(sid):
    t = w(sid, "నలభై")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— కాంటా వేసి అమ్మితే · నెలకు</div>
 <div style="margin-top:20px">{cnt(39756, t, 1.2, pre="₹", frm=34256, cls="sage", size=260)}</div>
 <div class="head" style="font-size:76px;margin-top:30px" data-in="{S('q14')}">ఒకే మంద · ఒకే కష్టం · తేడా <span class="gold">ఒక్క కాంటా</span></div></div>''', b=S("q15"))
    sfx(t, "ding", -3)
SPECIAL["q14"] = lambda s: None
@sp("k04")
def _(sid):
    t = w(sid, "ఇరవై"); t2 = w("k05", "రెండున్నర")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— 22 సెప్టెంబర్ 2026 · ములసాల, పెద్దపల్లి · ఒక్క పిడుగు</div>
 <div style="margin-top:20px">{cnt(25, t, .8, cls="red", size=320)}</div><div class="head" style="font-size:80px">గొర్రెలు</div>
 <div class="head" style="font-size:64px;margin-top:40px" data-in="{t2}">మా లెక్కలో ≈ <span class="red">₹2,50,000</span></div>{src("TELANGANA TODAY · DECCAN CHRONICLE · 22 SEP 2026")}</div>''', b=S("k06"))
    sfx(t, "hit", 0)
SPECIAL["k05"] = lambda s: None
@sp("k11")
def _(sid):
    t, t2 = w("k12", "పదమూడు"), w("k13", "పదమూడు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S(sid)}">— గొర్రెలు, మేకల బీమా · 26 సెప్టెంబర్ 2026 · కరీంనగర్</div>
 <div class="row" style="margin-top:30px;align-items:baseline;gap:20px" data-in="{t}">{cnt(13, t, .6, pre="₹", cls="gold", size=260)}<span class="te0" style="font-size:56px">/ గొర్రె / ఏడాది</span></div>
 <div class="head" style="font-size:60px;margin-top:20px" data-in="{w('k12','మిగతాది')}">మిగతా ప్రీమియం ప్రభుత్వమే</div>
 <div class="row" style="margin-top:40px;gap:30px;font-size:54px;font-weight:800" data-in="{t2}"><span>104 × ₹13 = <span class="gold">₹1,352</span></span><span class="gray">· రోజుకి ₹3.70</span></div>{src("DECCAN CHRONICLE · THE HANS INDIA · SEP 2026")}</div>''', b=S("k14"))
for x in ("k12","k13"): SPECIAL[x] = lambda s: None
@sp("v05")
def _(sid):
    t, t2 = w(sid, "ఎనభై"), w(sid, "ఏడు")
    card(sid, f'''<div class="center"><div class="eyebrow te" data-in="{S("v03")}">— 20 ఆడ గొర్రెలు + 1 పొట్టేలు · పెట్టుబడి ₹2,20,000</div>
 <div style="margin-top:30px" data-in="{t}">{cnt(87957, t, 1.0, pre="₹", cls="sage", size=170)}<span class="te0" style="font-size:50px"> / ఏడాది</span></div>
 <div style="margin-top:20px" data-in="{t2}">{cnt(7330, t2, .9, pre="₹", cls="gold", size=220)}<span class="te0" style="font-size:56px"> / నెల</span></div></div>''', a=S("v03"), b=S("v07"))
for x in ("v03","v04"): SPECIAL[x] = lambda s: None
@sp("f04")
def _(sid):
    R = [("f05","కాంటా వేసి అమ్మండి"),("f06","పండగ ముందు అమ్మండి"),("f07","టీకా · నట్టల మందు · ₹13 బీమా"),("f08","మొదటి ఏడాది డబ్బు పక్కన")]
    ts = [S(x) for x, _ in R] + [S("f09")]
    card(sid, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S(sid)}">— 4 నియమాలు</div>''' + "".join(
      f'<div class="row" style="margin-top:36px;gap:40px;font-size:66px;font-weight:800" data-in="{ts[i]}" data-on="{ts[i]},{ts[i+1]}"><span class="big gold" style="font-size:90px">{i+1}</span><span>{txt}</span></div>' for i, (_, txt) in enumerate(R)) + "</div>", b=S("f09"))
    for t in ts[:4]: sfx(t, "pop", -6)
for x in ("f05","f06","f07","f08"): SPECIAL[x] = lambda s: None
@sp("f11")
def _(sid):
    add(S(sid), E(sid) + 1.8, lt(("కొత్త లెక్కతో మళ్ళీ కలుద్దాం", S(sid)), head("పల్లె లెక్కల కోసం <span class='gold'>సబ్‌స్క్రైబ్</span>", S(sid) + .3, 80)) + sub(S(sid) + .3), video=vid("walk", 6))

# ---------- build ----------
chap_first = {}
for l in SCR:
    chap_first.setdefault(l["scene"], l["id"])
prev = None
for i, l in enumerate(SCR):
    sid = l["id"]
    for sc, n, title in CH:
        if chap_first.get(sc) == sid and prev:
            a0, a1 = chap_bounds(prev, sid); chapter(a0, a1, n, title)
    prev = sid
    if sid in SPECIAL: SPECIAL[sid](sid); continue
    on = l.get("onscreen", "")
    on = "" if on.startswith("CHAPTER") or on == "SUBSCRIBE" else on
    main, _, srcs = on.partition(" · SOURCE: ")
    parts = main.split(" · ")
    k = F.get(sid)
    t = S(sid) + .25
    if not k:  # dark text card
        body = f'<div class="center"><div class="head" style="font-size:92px" data-in="{t}">{te(main) if main else l["text"]}</div>' + (src(srcs) if srcs else "") + "</div>"
        card(sid, body); continue
    eyebrow = parts[0] if len(parts) > 1 else ""
    headline = " · ".join(parts[1:]) if len(parts) > 1 else parts[0]
    body = (head(te(headline), t + .15, 84 if len(headline) < 28 else 64) if headline else "")
    add(S(sid), endof(sid), lt((eyebrow or "అసలు లెక్క", t), body, srcs or None) if headline or eyebrow else "", **media(k, i))
    if NUM.search(headline): sfx(t + .15, "pop", -10)
# hook energy
sfx(0.05, "whoosh", -6); sfx(S("h05") + .4, "ding", -4); sfx(S("h06") + .3, "hit", -6)
SC.sort(key=lambda s: s["start"])
for a, b in zip(SC, SC[1:]):
    if b["start"] > a["end"] and b["cls"] != "paper": a["end"] = b["start"]
os.makedirs(f"{EP}/graphics", exist_ok=True)
json.dump(SC, open(f"{EP}/graphics/scenes.json", "w"), ensure_ascii=False, indent=1)
json.dump(sorted(SFX, key=lambda x: x["t"]), open(f"{EP}/graphics/sfx.json", "w"), ensure_ascii=False, indent=1)
print(len(SC), "scenes", len(SFX), "sfx", "end", SC[-1]["end"])
