# Natu kodi (200 country chickens) edit plan -> graphics/scenes.json + graphics/sfx.json
import os
EP = os.path.dirname(os.path.abspath(__file__))
exec(open(f"{EP}/plan_head.py").read().replace('EP = os.path.dirname(os.path.abspath(__file__))', f'EP = "{EP}"'))

# photo keys chosen from the Commons contact sheets (see footage/sheet_*.jpg)
P = json.load(open(f"{EP}/photos.json"))
def pk(name): return P[name]

def row(lbl, val_html, t, size=56):
    return f'<div class="row" style="margin-top:36px;justify-content:space-between;font-size:{size}px;font-weight:800" data-in="{t}"><span>{lbl}</span>{val_html}</div>'

# ================= HOOK (movement + one clear question in 15 s) =================
t1 = w("s001", "లక్ష")
add(0, S("s002"), lt(("యూట్యూబ్‌లో చెప్పేది", 0.3),
    head('200 నాటుకోళ్లు = నెలకు <span class="gold">₹1 లక్ష</span>?', t1, 84)), video=vid("yard", 0))
sfx(0.05, "whoosh", -6); sfx(t1, "pop", -6)
add(S("s002"), S("s003"), lt(("మేము", S("s002")), head('ప్రతి రూపాయి <span class="gold">లెక్క</span> వేశాం', S("s002") + .2, 84)), video=vid("chicks", 0))
a, b = w("s003", "రెండున్నర"), w("s003", "పదమూడు")
add(S("s003"), S("s005"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s003')}">— అదే ఫామ్ · నెలకు సగటు</div>
 <div class="row" style="margin-top:60px;gap:140px">
  <div data-in="{a}"><div class="eyebrow te">ఒకడికి</div>{cnt(2458, a, .8, pre="₹", cls="red", size=170, tick=False)}</div>
  <div data-in="{b}"><div class="eyebrow te">ఇంకొకడికి</div>{cnt(13168, b, .9, pre="₹", cls="gold", size=170, tick=False)}</div></div>
 <div class="head" style="font-size:60px;margin-top:60px" data-in="{w('s004','కోళ్లు')}">కోళ్లు అవే · మేత అదే · <span class="gold">కష్టం అదే</span></div></div>''', cls="dark", xf=0.2)
sfx(a, "pop", -6); sfx(b, "ding", -4)
add(S("s005"), S("s006"), lt(("తేడా ఎక్కడ?", S("s005")), head('ఒక్క <span class="gold">ప్రశ్న</span> నిర్ణయిస్తుంది', S("s005") + .2, 90)
    + pill("జవాబు చివర్లో", w("s005", "చివరిలో"), "gold")), video=vid("trader", 0.0))
sfx(S("s005") + .2, "hit", -6)
add(S("s006"), E("s007") + 0.2, lt(("సంక్రాంతి వస్తోంది", S("s006")), head('నాటుకోడికి <span class="gold">అసలు సీజన్</span>', w("s006", "ఊర్లలో"), 84)
    + pill("అంచనాలు · ప్రతి ధరకు ఆధారం", w("s007", "ఇవి"), "sage")), photo=pk("sankranti"), move="in")

# ================= CLEAR: live kilo vs meat kilo, batch vs monthly =================
a0, a1 = chap_bounds("s007", "s008"); chapter(a0, a1, 1, "ముందు ఒక్క మాట")
t9, t11, t12 = w("s009", "బతికిన"), w("s011", "ఒకటిన్నర"), w("s012", "మూడు")
add(S("s008"), S("s011"), lt(("ఈ వీడియోలో కిలో ధర అంటే", S("s008") + .1),
    head('<span class="gold">బతికిన కోడి</span> తూకం ధర', t9, 92)
    + f'<div style="margin-top:20px;font-size:52px;font-weight:700" data-in="{w("s010","షాపులో")}"><span class="strike">కోసిన చికెన్ కిలో<i data-draw="{w("s010","కాదు")},.5"></i></span> <span class="gray">కాదు</span></div>'),
    photo=pk("hen"), move="in")
add(S("s011"), S("s013"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s011')}">— ఒకే కోడి · రెండు ధరలు · రెండూ నిజమే</div>
 <div class="row" style="margin-top:70px;gap:70px;align-items:center">
  <div style="text-align:center" data-in="{t11}"><div class="big" style="font-size:150px">1.5 కిలో</div><div class="te0" style="font-size:44px">బతికిన కోడి</div>
     <div class="big gold" style="font-size:90px;margin-top:24px" data-in="{t12}">₹350/కిలో</div></div>
  <div class="big gray" style="font-size:120px" data-in="{t11+.6}">→</div>
  <div style="text-align:center" data-in="{w('s011','మాంసం')}"><div class="big" style="font-size:150px">1 కిలో</div><div class="te0" style="font-size:44px">మాంసం</div>
     <div class="big red" style="font-size:90px;margin-top:24px" data-in="{w('s012','ఐదు')}">₹500+/కిలో</div></div>
 </div></div>''', cls="dark", xf=0.2)
sfx(t12, "pop", -6)
t14 = w("s014", "నాలుగు")
add(S("s013"), E("s015") + 0.2, f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s013')}">— రెండోది · ఇది జీతం కాదు</div>
 <div class="row" style="margin-top:60px;gap:18px" data-in="{t14}">''' + "".join(
    f'<div style="width:96px;height:120px;border-radius:12px;background:{"var(--gold)" if m in (3,7,11) else "#2a2622"};display:flex;align-items:center;justify-content:center;font-family:Inter;font-weight:800;font-size:36px;color:{"#1b1714" if m in (3,7,11) else "var(--gray)"}" data-in="{t14+.08*m}">{"₹" if m in (3,7,11) else m+1}</div>' for m in range(12)) + f'''</div>
 <div style="margin-top:40px;font-size:48px;font-weight:800" data-in="{t14+1}">డబ్బు వచ్చేది <span class="gold">4 నెలలకు ఒకసారి</span> · బ్యాచ్ అమ్మినప్పుడు</div>
 <div style="margin-top:40px" data-in="{w('s015','పన్నెండుతో')}"><span class="pill gold" style="font-size:40px">"నెలకు" = ఏడాది లాభం ÷ 12 · సగటు</span></div>
</div>''', cls="dark", xf=0.2)

# ================= INVEST =================
a0, a1 = chap_bounds("s015", "s016"); chapter(a0, a1, 2, "పెట్టుబడి")
t18, t19, t21, t22 = w("s018", "అరవై"), w("s019", "పది"), w("s021", "తొమ్మిది"), w("s022", "ఎనభై")
add(S("s016"), S("s020"), lt(("షెడ్డు · 400 చదరపు అడుగులు", S("s016")),
    f'<div class="row" style="align-items:baseline">{cnt(60000, t18, .9, pre="₹", size=150)}<span class="te0" style="font-size:44px">· ₹150/అడుగు</span></div>'
    + pill("తొట్టెలు · నీళ్ల డబ్బాలు · బల్బులు ₹10,000", t19, "gold")) + hud(0, -70000, t19), video=vid("feed", 0))
add(S("s020"), S("s022"), lt(("నాటుకోడి పిల్లలు", S("s020")),
    f'<div class="row" style="align-items:baseline">{cnt(45, w("s020","నలభై"), .6, pre="₹", cls="gold", size=150)}<span class="te0" style="font-size:44px">/పిల్ల</span></div>'
    + pill("200 × ₹45 = ₹9,000", t21, "gold"), "INDIAMART · HYDERABAD CHICK LISTINGS") + hud(-70000, -79000, t21), video=vid("chicks", 1.0))
add(S("s022"), E("s024") + 0.2, f'''<div class="center"><div class="eyebrow te" data-in="{S('s022')}">— మొదట్లో పెట్టేది</div>
 <div style="margin-top:10px">{cnt(79000, t22, 1.0, pre="₹", cls="gold", size=220)}</div>
 <div class="row" style="margin-top:30px;gap:24px;font-size:40px;font-weight:700" data-in="{w('s022','మేకల')}"><span class="gray">మేకల ఫామ్ ₹5,00,000</span><span>→</span><span>నాటుకోళ్లు ₹79,000</span></div>
 <div class="head red" style="font-size:64px;margin-top:50px" data-in="{w('s023','అసలు')}">అసలు ఖర్చు ఇంకా రాలేదు…</div></div>''' + hud(-79000, -79000, 0), cls="dark", xf=0.2)
sfx(w("s023", "అసలు"), "hit", -6)

# ================= DAY =================
a0, a1 = chap_bounds("s024", "s025"); chapter(a0, a1, 3, "ఫామ్‌లో ఒక రోజు")
B = 0  # per-batch pocket from here
add(S("s025"), S("s027"), lt(("తెల్లవారుజాము 5:00", S("s025")), head("కోళ్ల అరుపులతో <span class='gold'>రోజు మొదలు</span>", w("s026", "కోళ్ల"), 80)) + hud(0, -9000, w("s025","ఒక"), "ఒక బ్యాచ్ ఖర్చు"), video=vid("yard", 3.0))
add(S("s027"), S("s028"), lt(("ముందు నీళ్లు", S("s027")), head("మురికి నీళ్లు = <span class='red'>జబ్బులు</span>", w("s027", "మురికి"), 80)) + hud(-9000, -9000, 0, "ఒక బ్యాచ్ ఖర్చు"), photo=pk("shed"), move="r")
t28, t29, t30, t31 = w("s028", "ఐదు"), w("s029", "ముప్పై"), w("s030", "నూట"), w("s031", "ఇరవై")
add(S("s028"), S("s031"), lt(("తర్వాత మేత", S("s028")),
    f'<div class="row" style="align-items:baseline;gap:20px" data-in="{t28}"><span class="big" style="font-size:120px">5 కిలో</span><span class="te0" style="font-size:44px">/కోడి · 4 నెలల్లో</span></div>'
    + f'<div class="row" style="margin-top:10px;align-items:baseline;gap:20px" data-in="{t29}"><span class="big gray" style="font-size:80px">× ₹30</span><span class="big red" style="font-size:110px" data-in="{t30}">= ₹150</span></div>') + hud(-9000, -9000, 0, "ఒక బ్యాచ్ ఖర్చు"), video=vid("feed", 2.5))
add(S("s031"), S("s033"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s031')}">— ఒక బ్యాచ్ మేత</div>
 <div>{cnt(27000, t31, 1.0, pre="₹", cls="red", size=230)}</div>
 <div class="row" style="margin-top:40px;gap:50px;font-size:52px;font-weight:800" data-in="{w('s032','పిల్లల')}"><span class="gray">పిల్లలు ₹9,000</span><span class="red">మేత = 3×</span><span class="gold" data-in="{w('s032','అరవై')}">ఖర్చులో 60%</span></div></div>''' + hud(-9000, -36000, t31, "ఒక బ్యాచ్ ఖర్చు"), cls="dark", xf=0.2)
sfx(w("s032", "అరవై"), "hit", -6)
add(S("s033"), S("s034"), lt(("మధ్యాహ్నం · బయట", S("s033")), head('గద్దలు · పిల్లులు · కుక్కలు', w("s033", "గద్దలు"), 80)) + hud(-36000, -36000, 0, "ఒక బ్యాచ్ ఖర్చు"), photo=pk("kite"), move="in")
add(S("s034"), S("s035"), lt(("సాయంత్రం · రాత్రి", S("s034")), head("లెక్కపెట్టి లోపలికి · <span class='gold'>బల్బు వేడి</span>", S("s034") + .2, 74)) + hud(-36000, -36000, 0, "ఒక బ్యాచ్ ఖర్చు"), video=vid("chicks", 5.0))
add(S("s035"), E("s036") + 0.2, f'''<div class="center"><div class="head" style="font-size:84px" data-in="{S('s035')+.1}">ఇంకా ఒక్క కోడి కూడా <span class="red">అమ్మలేదు</span></div>
 <div class="head" style="font-size:70px;margin-top:30px" data-in="{w('s036','ఓనరే')}">ఇదంతా చేసేది <span class="gold">ఓనరే</span></div>
 <div class="eyebrow te" style="margin-top:24px" data-in="{w('s036','గుర్తు')}">— గుర్తుపెట్టుకోండి</div></div>''' + hud(-36000, -36000, 0, "ఒక బ్యాచ్ ఖర్చు"), cls="dark", xf=0.2)

# ================= HIDDEN =================
a0, a1 = chap_bounds("s036", "s037"); chapter(a0, a1, 4, "ఎవరూ చెప్పని నిజం")
add(S("s037"), S("s038"), f'''<div class="center"><div class="head" style="font-size:96px" data-in="{S('s037')+.1}">ఇది చాలా మందికి <span class="gold">తెలియదు</span></div></div>''', cls="dark", xf=0.2)
t38, t39 = w("s038", "నలభై"), w("s039", "నాలుగు")
add(S("s038"), S("s041"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s038')}">— అమ్మే బరువు రావడానికి</div>
 <div class="row" style="margin-top:60px" data-in="{t38}"><div style="width:380px;font-size:52px;font-weight:800">బ్రాయిలర్</div><div class="bar" style="width:{1000*40/120:.0f}px;background:var(--gray)" data-draw="{t38},.6"></div><span class="big gray" style="font-size:70px">40 రోజులు</span></div>
 <div class="row" style="margin-top:40px" data-in="{t39}"><div style="width:380px;font-size:52px;font-weight:800">నాటుకోడి</div><div class="bar" style="width:880px;background:var(--gold)" data-draw="{t39},1.2"></div></div>
 <div class="big gold" style="font-size:90px;margin-top:10px;margin-left:380px" data-in="{t39+.8}">4 నెలలు</div>
 <div style="margin-top:40px;font-size:46px;font-weight:700" data-in="{w('s040','మధ్యలో')}">మధ్యలో ఆదాయం <span class="red">₹0</span> · మేత మాత్రం రోజూ</div>
</div>''' + hud(-36000, -36000, 0, "ఒక బ్యాచ్ ఖర్చు"), cls="dark", xf=0.2)
add(S("s041"), S("s042"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s041')}">— అంటే సంవత్సరానికి</div>
 <div class="big gold" style="font-size:280px" data-pop="{w('s041','మూడు')}">3</div><div class="head" style="font-size:70px">బ్యాచ్‌లే</div></div>''', cls="dark", xf=0.2)
sfx(w("s041", "మూడు"), "pop", -4)
add(S("s042"), S("s045"), lt(("ఇంకో దాక్కున్న నిజం", S("s042")),
    head('నాటుకోడి పేరుతో <span class="red">సోనాలి</span> పిల్లలు', w("s042", "నాటుకోడి"), 74)
    + pill("కొనేవాడు గుర్తుపడితే కిలోకి −₹100", w("s043", "కొనేవాడు"), "red")
    + pill("పిల్లలు ఎక్కడ కొంటున్నారు? = మొదటి జాగ్రత్త", w("s044", "అందుకే"), "gold")), photo=pk("chick2"), move="in")
t45, t46, t47 = w("s045", "పదిహేను"), w("s046", "నూట"), w("s047", "రెండు")
add(S("s045"), S("s048"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s045')}">— ఒక బ్యాచ్ పట్టుబడి</div>
 {row("200 పిల్లలు", f'<span class="red" data-in="{t45}">− 15% చనిపోతాయి</span>', S("s045")+.2)}
 {row("మిగిలేవి", cnt(170, t46, .8, size=100, tick=False), t46)}
 {row("ఒక్కో కోడి", '<span class="big" style="font-size:100px">1.4 కిలో</span>', w("s046","ఒక్కోటి"))}
 <div class="rule" style="margin-top:40px" data-draw="{t47-.3},.5"></div>
 {row("మొత్తం · బతికిన బరువు", f'<span>{cnt(238, t47, 1.0, cls="gold", size=140)}<span class="te0" style="font-size:48px"> కిలోలు</span></span>', t47, 60)}
</div>''' + hud(-36000, -36000, 0, "ఒక బ్యాచ్ ఖర్చు"), cls="dark", xf=0.2)
add(S("s048"), E("s048") + 0.2, lt(("అసలు ప్రశ్న", S("s048")), head('ఎవరికి? <span class="gold">ఎంతకు?</span>', S("s048") + .3, 110)), video=vid("trader", 2.0))
sfx(S("s048") + .3, "hit", -4)

# ================= COUNT =================
a0, a1 = chap_bounds("s048", "s049"); chapter(a0, a1, 5, "అసలు లెక్క")
t50, t51, t52 = w("s050", "నలభై"), w("s051", "ఎనభై"), w("s052", "ముప్పై")
add(S("s049"), S("s053"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s049')}">— ఒక బ్యాచ్ · వ్యాపారికి కిలో ₹350</div>
 {row("ఖర్చు · పిల్లలు, మేత, మందులు, కరెంట్", '<span class="big red" style="font-size:100px">−₹45,000</span>', t50, 48)}
 {row("238 కిలో × ₹350", cnt(83300, t51, 1.0, pre="₹", cls="sage", size=100, tick=False), w("s051","ఊరికి"), 48)}
 <div class="rule" style="margin-top:40px" data-draw="{t52-.3},.5"></div>
 {row("ఒక బ్యాచ్ లాభం", cnt(38300, t52, 1.0, pre="₹", cls="gold", size=140), t52, 60)}
</div>''' + hud(-45000, 38300, t51, "ఒక బ్యాచ్"), cls="dark", xf=0.2)
t54, t55 = w("s054", "ఎనిమిది"), w("s055", "ఎనిమిది")
add(S("s053"), S("s056"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s053')}">— 4 నెలల కష్టం · ఏడాదికి 3 బ్యాచ్‌లు · షెడ్డు అరుగుదల పోను</div>
 <div class="row" style="margin-top:40px;gap:30px;font-size:46px;font-weight:700" data-in="{w('s054','సంవత్సరానికి')}"><span>₹38,300 × 3 − ₹14,000</span><span class="gray">÷ 12</span></div>
 <div style="margin-top:20px">{cnt(8408, t54, 1.1, pre="₹", cls="gold", size=240)}</div><div class="eyebrow te">నెలకు సగటు</div>
 <div class="head" style="font-size:72px;margin-top:30px" data-in="{w('s055','లక్ష')}"><span class="strike">₹1,00,000<i data-draw="{w('s055','కాదు')},.5"></i></span> &nbsp;కాదు</div></div>''', cls="dark", xf=0.2)
sfx(w("s055", "కాదు"), "hit", -4)
add(S("s056"), S("s057"), lt(("మా లెక్క", S("s056")), head("ఉపయోగపడితే <span class='gold'>సబ్‌స్క్రైబ్</span>", S("s056") + .3, 74)) + sub(S("s056") + .2), video=vid("yard", 6.0))
add(S("s057"), E("s058") + 0.2, f'''<div class="center"><div class="eyebrow te" data-in="{S('s057')}">— గుర్తుందా? పని అంతా ఓనరే</div>
 <div class="row" style="margin-top:40px;gap:40px;font-size:56px;font-weight:800" data-in="{w('s057','మనిషిని')}"><span>₹8,408</span><span class="red">− పనివాడి జీతం</span><span class="gray">≈</span><span class="big red" style="font-size:120px">₹0</span></div>
 <div class="head gold" style="font-size:80px;margin-top:60px" data-in="{w('s058','పదమూడు')}">మరి ₹13,000 ఎలా?</div></div>''', cls="dark", xf=0.2)

# ================= PRICE (the one question) =================
a0, a1 = chap_bounds("s058", "s059"); chapter(a0, a1, 6, "ఆ ఒక్క ప్రశ్న")
add(S("s059"), S("s060"), f'''<div class="center"><div class="head" style="font-size:100px" data-in="{S('s059')+.1}">మీ కోడిని <span class="gold">ఎవరికి</span> అమ్ముతున్నారు?</div></div>''', cls="dark", xf=0.2)
sfx(S("s059") + .1, "hit", -4)
add(S("s060"), S("s061"), lt(("ఊరికి వచ్చిన వ్యాపారి", S("s060")), head("చేత్తో ఎత్తి చూసి · <span class='red'>ఒక ధర</span>", w("s060", "చేత్తో"), 80)), video=vid("trader", 4.0))
t61a, t61b = w("s061", "ఐదు"), w("s061", "ఎనిమిది")
add(S("s061"), S("s063"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s061')}">— అదే కోడి · బతికిన కిలో</div>
 <div class="row" style="margin-top:60px" data-in="{S('s061')+.2}"><div style="width:420px;font-size:52px;font-weight:800">వ్యాపారి ఇచ్చేది</div><div class="bar" style="width:{900*350/800:.0f}px;background:var(--gray)" data-draw="{S('s061')+.2},.6"></div><span class="big" style="font-size:70px">₹350</span></div>
 <div class="row" style="margin-top:40px" data-in="{t61a}"><div style="width:420px;font-size:52px;font-weight:800">పట్టణంలో</div><div class="bar" style="width:{900*500/800:.0f}px;background:var(--gold)" data-draw="{t61a},.7"></div><span class="big gold" style="font-size:70px">₹500+</span></div>
 <div class="row" style="margin-top:40px" data-in="{t61b}"><div style="width:420px;font-size:52px;font-weight:800">ఈ ఏడాది కొన్ని చోట్ల</div><div class="bar" style="width:900px;background:var(--red)" data-draw="{t61b},.8"></div><span class="big red" style="font-size:70px">₹800</span></div>
 <div style="margin-top:50px;font-size:46px;font-weight:700" data-in="{w('s062','మధ్యలో')}">మధ్యలో తేడా <span class="gold">ఎవరికి?</span></div>
</div>{src("INDIAMART LISTINGS · NEWS, MAR 2026")}''', cls="dark", xf=0.2)
add(S("s063"), E("s064") + 0.2, lt(("కొనేవాళ్లకు కావాల్సింది", S("s063")), head('<span class="gold">నమ్మకం</span>', w("s063", "నమ్మకం"), 120)
    + pill("ఎవరి ఫామ్? ఏం తిని పెరిగింది?", w("s064", "ఎవరి"), "sage")), photo=pk("hen2"), move="l")
add(S("s065"), S("s068"), lt(("వాట్సాప్ · ఊరి కస్టమర్లు · ఆదివారం", S("s065")),
    f'<div class="row" style="align-items:baseline;gap:24px" data-in="{w("s066","నాలుగు")}"><span class="big gold" style="font-size:130px">₹450</span><span class="big gray" style="font-size:70px">− ₹20 = ₹430</span></div>'
    + f'<div class="row" style="margin-top:16px;align-items:baseline" data-in="{w("s067","యాభై")}"><span class="te0" style="font-size:44px">ఒక బ్యాచ్ లాభం&nbsp;</span>{cnt(57340, w("s067","యాభై"), 1.0, pre="₹", cls="sage", size=110, tick=False)}</div>')
    + hud(8408, 13168, w("s067", "పదమూడు"), "నెలకు సగటు"), photo=pk("phone"), move="in")
sfx(w("s067", "పదమూడు"), "ding", -2)
add(S("s068"), S("s071"), lt(("సంక్రాంతి · పండగ వారం", S("s068")),
    head('పట్నం నుంచి ఊరికి · <span class="gold">నాటుకోడి కూర</span>', w("s069", "పట్నం"), 70)
    + pill("కొనేవాళ్లే ఫామ్ దగ్గరికి · బేరం తక్కువ, ధర ఎక్కువ", w("s070", "ఆ"), "gold")) + hud(13168, 13168, 0, "నెలకు సగటు"), photo=pk("curry"), move="in")
t72 = w("s072", "సెప్టెంబర్")
add(S("s071"), S("s073"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s071')}">— పండగ వారం డిమాండ్ రెట్టింపు · ప్లాన్ చేస్తే వచ్చేది</div>
 <div style="position:relative;margin-top:110px;width:1300px;height:6px;background:#3a3631" data-in="{S('s071')+.2}">
  <div class="rule" style="position:absolute;left:0;top:0;height:6px;width:1300px" data-draw="{t72},1.4"></div></div>
 <div class="row" style="justify-content:space-between;width:1300px;margin-top:30px;font-size:52px;font-weight:800">
  <span data-in="{t72}">సెప్టెంబర్ మధ్యలో · పిల్లలు</span><span class="gray" data-in="{t72+.5}">4 నెలలు</span><span class="gold" data-in="{w('s072','సంక్రాంతి')}">సంక్రాంతి · రెడీ</span></div>
</div>''' + hud(13168, 13168, 0, "నెలకు సగటు"), cls="dark", xf=0.2)
add(S("s073"), S("s075"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s073')}">— నెలకు సగటు · ఎవరికి అమ్మారు?</div>
 {row("మీరే నేరుగా · ₹450", '<span class="big gold" style="font-size:100px">₹13,168</span>', S("s073")+.1)}
 {row("వ్యాపారి · ₹350", '<span class="big" style="font-size:100px">₹8,408</span>', S("s073")+.3)}
 {row("వ్యాపారి · ₹250", cnt(2458, w("s073","రెండున్నర"), .9, pre="₹", cls="red", size=100, tick=False), w("s073","రెండు"))}
 <div style="margin-top:40px;font-size:44px;font-weight:700" data-in="{w('s074','వంద')}">కిలోకి ₹100 తగ్గితే · సంపాదన <span class="red">మూడో వంతు</span></div>
</div>''' + hud(13168, 2458, w("s073", "రెండున్నర"), "నెలకు సగటు"), cls="dark", xf=0.2)
sfx(w("s074", "వంద"), "hit", -6)
add(S("s075"), E("s075") + 0.2, lt(("కానీ", S("s075")), head('ఒక్క <span class="red">జబ్బుతో</span> పోవచ్చు', w("s075", "ఒక్క"), 100)), video=vid("feed", 6.0), full=True)

# ================= RISK =================
a0, a1 = chap_bounds("s075", "s076"); chapter(a0, a1, 7, "ఒక్క జబ్బు")
add(S("s076"), S("s078"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s076')}">— ఎవరూ మాట్లాడని భయం</div>
 <div class="head red" style="font-size:130px;margin-top:20px" data-pop="{w('s076','రాణిఖేత్')}">రాణిఖేత్</div>
 <div class="head" style="font-size:64px;margin-top:30px" data-in="{w('s077','సగం')}">కొన్ని రోజుల్లో <span class="red">సగం కోళ్లు</span></div></div>''', cls="dark", xf=0.2)
sfx(w("s076", "రాణిఖేత్"), "hit", -2)
add(S("s078"), S("s080"), lt(("మొదటి గుర్తులు", S("s078")),
    pill("తల వంచుకుని కూర్చోవడం", w("s078", "తల"), "red") + pill("మేత ముట్టవు", w("s078", "మేత"), "red") + pill("పచ్చ రెట్ట", w("s078", "పచ్చ"), "red")
    + pill("ఆ రోజే పశువైద్యుడికి ఫోన్", w("s079", "పశువైద్యుడికి"), "gold")), photo=pk("hen3"), move="in")
t80 = w("s080", "నలభై")
add(S("s080"), S("s081"), f'''<div class="center"><div class="eyebrow te" data-in="{S('s080')}">— ఒక బ్యాచ్ పోతే</div>
 <div>{cnt(45000, t80, 1.0, pre="−₹", cls="red", size=230)}</div><div class="head" style="font-size:60px" data-in="{w('s080','కష్టం')}">4 నెలల కష్టం · <span class="red">సున్నా</span></div></div>''', cls="dark", xf=0.2)
sfx(t80 + 1.0, "hit", -4)
add(S("s081"), S("s083"), lt(("మంచి వార్త", S("s081")), head('టీకా ఉంది · <span class="gold">కోడికి కొన్ని రూపాయలే</span>', w("s081", "టీకా"), 72)
    + pill("ఖర్చు కాదు · బీమా", w("s082", "బీమా") - .4, "sage")), photo=pk("vaccine"), move="r")
add(S("s083"), S("s085"), lt(("ఎండాకాలం", S("s083")), head('వేడి = <span class="red">కోళ్లు కుప్పకూలుతాయి</span>', w("s083", "వేడి"), 72)
    + pill("షెడ్డు మీద గడ్డి · చల్లని నీళ్లు", w("s084", "షెడ్డు"), "gold")), photo=pk("shed2"), move="l")
t85 = w("s085", "ముప్పై")
add(S("s085"), E("s086") + 0.2, lt(("గద్దలు", S("s085")),
    f'<div class="row" style="align-items:baseline;gap:20px"><span class="te0" style="font-size:50px">రోజుకు 1 పిల్ల =</span>{cnt(30, t85, .7, cls="red", size=140)}<span class="te0" style="font-size:50px">/నెల</span></div>'
    + pill("బయట వదిలే చోట పైన వల", w("s086", "వల"), "gold")), photo=pk("kite2"), move="in")

# ================= YOUR VERSION =================
a0, a1 = chap_bounds("s086", "s087"); chapter(a0, a1, 8, "మీ వెర్షన్")
add(S("s087"), S("s089"), lt(("ఉద్యోగం చేస్తూనే", S("s087")), head('200 కాదు · <span class="gold">50 పిల్లలతో</span> మొదలు', w("s088", "యాభై"), 84)), photo=pk("backyard"), move="in")
add(S("s089"), S("s092"), lt(("ఇంటి వెనక", S("s089")),
    pill("మిగిలిన అన్నం · కూరగాయల తొక్కలు = మేత ఖర్చు తక్కువ", w("s089", "అన్నం"), "sage")
    + f'<div class="row" style="margin-top:20px;align-items:baseline" data-in="{w("s090","పదిహేను")}"><span class="te0" style="font-size:44px">పెట్టుబడి&nbsp;</span>{cnt(15000, w("s090","పదిహేను"), .8, pre="≈₹", cls="gold", size=120, tick=False)}</div>'
    + pill("ఉదయం 30 ని · సాయంత్రం 30 ని", w("s091", "అరగంట"), "gold")), video=vid("chicks", 3.0))
t92 = w("s092", "పది")
add(S("s092"), E("s093") + 0.2, f'''<div class="center"><div class="eyebrow te" data-in="{S('s092')}">— సంక్రాంతి ముందు అమ్మితే · 4 నెలల్లో</div>
 <div>{cnt(10000, t92, 1.0, pre="≈₹", cls="gold", size=230)}</div>
 <div class="head" style="font-size:56px;margin-top:30px" data-in="{w('s093','దీంతో')}">మేత · జబ్బులు · కస్టమర్లు నేర్చుకుని → <span class="gold">తర్వాతే పెద్ద ఫామ్</span></div></div>''', cls="dark", xf=0.2)
sfx(t92 + 1.0, "ding", -2)

# ================= VERDICT =================
a0, a1 = chap_bounds("s093", "s094"); chapter(a0, a1, 9, "మా తీర్పు")
add(S("s094"), S("s096"), lt(("మొత్తానికి · మా లెక్క ప్రకారం", S("s094")), head('నెలకు లక్ష రాదు · <span class="sage">సరిగ్గా చేస్తే నష్టం రాదు</span>', w("s095", "నెలకు"), 70)), video=vid("yard", 1.0))
v1, v2 = w("s097", "ఎనిమిది"), w("s097", "పదమూడు")
add(S("s096"), S("s099"), f'''<div style="{BOX}"><div class="eyebrow te" data-in="{S('s096')}">— అదే కోడి · అదే మేత · అదే కష్టం · నెలకు సగటు</div>
 {row("వ్యాపారికి అమ్మితే", cnt(8408, v1, .8, pre="₹", size=110, tick=False), w("s097","వ్యాపారికి"))}
 {row("మీరే నేరుగా అమ్మితే", cnt(13168, v2, .9, pre="₹", cls="gold", size=110, tick=False), w("s097","మీరే"))}
 <div style="margin-top:50px;font-size:50px;font-weight:800" data-in="{w('s098','ఎవరికి')}">తేడా కోళ్లలో లేదు · <span class="gold">ఎవరికి అమ్మారు</span></div>
</div>''', cls="dark", xf=0.2)
sfx(v1, "pop", -6); sfx(v2, "ding", -4)
t100 = w("s100", "మంచి")
add(S("s099"), S("s101"), f'''<div class="center"><div class="row" style="gap:60px;font-size:64px;font-weight:800"><span data-in="{w('s099','బంగారు')}"><span class="strike">బంగారు బాతు<i data-draw="{w('s099','కాదు')},.4"></i></span></span><span data-in="{w('s099','నష్టాల')}"><span class="strike">నష్టాల బావి<i data-draw="{w('s099','కూడా')},.4"></i></span></span></div>
 <div class="row" style="gap:20px;margin-top:60px;flex-wrap:wrap;justify-content:center">
  <span class="pill gold" data-in="{t100}">మంచి పిల్లలు</span><span class="pill gold" data-in="{w('s100','టీకా')}">సమయానికి టీకా</span><span class="pill gold" data-in="{w('s100','పండగకు')}">పండగ ప్లానింగ్</span><span class="pill gold" data-in="{w('s100','సొంత')}">సొంత కస్టమర్లు</span></div></div>''', cls="dark", xf=0.2)
add(S("s101"), S("s102"), lt(("కామెంట్‌లో చెప్పండి", S("s101")), head('మీ ఊర్లో నాటుకోడి కిలో <span class="gold">₹ ఎంత?</span>', w("s101", "మీ"), 80)), video=vid("trader", 6.0))
add(S("s102"), END, f'''<div class="center"><div class="head" style="font-size:84px" data-in="{S('s102')+.1}">ఇంకో కొత్త <span class="gold">లెక్కతో</span> మళ్ళీ కలుద్దాం</div>
 <div class="rule" style="width:200px;margin-top:40px" data-draw="{S('s102')+.6},.6"></div></div>''', cls="dark", xf=0.3)


# retention fix: rows/labels appear within ~1.5 s of a card opening; numbers still roll on the spoken word
import re as _re
for _s in SC:
    if _s.get("cls") != "dark": continue
    _k=[0]
    def _rep(m):
        t=float(m.group(2)); nt=min(t, _s["start"]+0.35+0.3*_k[0]); _k[0]+=1
        return m.group(1)+f'data-in="{nt:.3f}"'
    _s["html"]=_re.sub(r'(<div class="row"[^>]*?)data-in="([0-9.]+)"', _rep, _s["html"])

SC.sort(key=lambda s: s["start"])
for i in range(len(SC) - 1): SC[i]["end"] = SC[i + 1]["start"]
SC[-1]["end"] = END
os.makedirs(f"{EP}/graphics", exist_ok=True)
json.dump(SC, open(f"{EP}/graphics/scenes.json", "w"), ensure_ascii=False, indent=0)
json.dump(sorted(SFX, key=lambda x: x["t"]), open(f"{EP}/graphics/sfx.json", "w"), indent=0)
print(len(SC), "scenes until", END, "·", len(SFX), "sfx")
