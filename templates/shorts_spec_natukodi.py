import json
def row(label, val, cls="gold", size=84):
    return f'<div class="card"><div class="lab">{label}</div><div class="num {cls}" style="font-size:{size}px">{val}</div></div>'
segs = [(0.2, 17.3), (230.2, 246.6), (251.2, 261.5), (272.1, 276.0)]
L = [b - a for a, b in segs]; st = [sum(L[:i]) for i in range(4)]
o = [st[i] - segs[i][0] for i in range(4)]
T = sum(L)
cards = [
  (0.5, 7.3, 0, row("యూట్యూబ్‌లో చెప్పేది", "నెలకు ₹1,00,000?", "gray")),
  (8.6, 17.1, 0, row("ఒకడికి · నెలకు", "₹2,458", "red")),
  (10.9, 17.1, 1, row("ఇంకొకడికి · అదే ఫామ్", "₹13,168", "gold")),
  (231.0+o[1], st[2], 0, row("ఒక బ్యాచ్ ఖర్చు · 200 పిల్లలు", "− ₹45,000", "red")),
  (239.0+o[1], st[2], 1, row("238 కిలో బతికిన బరువు × ₹350", "₹83,300", "sage")),
  (243.6+o[1], st[2], 2, row("4 నెలల లాభం", "₹38,300", "gold")),
  (252.0+o[2], st[3], 0, row("నెలకు సగటు (ఏడాది ÷ 12)", "₹8,408", "gold")),
  (259.2+o[2], st[3], 1, '<div class="verdict"><span class="red">₹1 లక్ష కాదు</span></div>'),
  (st[3]+0.2, T, 0, '<div class="card"><div class="q">మరి నెలకు ₹13,168 ఎలా?</div><div class="num gold" style="font-size:72px">జవాబు ఫుల్ వీడియోలో</div></div>'),
  (st[3]+1.6, T, 1, '<div class="card"><div class="lab">పైన లింక్ నొక్కండి · సబ్‌స్క్రైబ్ చేయండి</div><div class="num sage" style="font-size:64px">▶ 8 నిమిషాల అసలు లెక్క</div></div>'),
]
SH = [dict(name="Short1_NatuKodi_1lakh", tag="నాటుకోడి", segs=segs,
  top=('200 నాటుకోళ్లు', 'నెలకు <span class="gold">₹1 లక్ష?</span>'), cards=cards)]
json.dump(SH, open("shorts_spec.json", "w"), ensure_ascii=False, indent=1)
print(round(T,1))
