# Fish-pond episode edit plan -> graphics/scenes.json + graphics/sfx.json
import json, os
EP = os.path.dirname(os.path.abspath(__file__))
TLJ = json.load(open(f"{EP}/timeline.json")); TL = {l["id"]: l for l in TLJ["lines"]}
END = TLJ["duration"]
W = json.load(open(f"{EP}/audio/words.json"))
M = json.load(open(f"{EP}/footage/candidates.json"))
words = {}
for ch in W:
    ws = [x for x in ch["words"] if x["text"].strip()]
    for sid in ch["ids"]:
        l = TL[sid]; words[sid] = [x for x in ws if l["start"] - 0.15 <= x["start"] < l["end"] + 0.05]
S = lambda sid: TL[sid]["start"]
E = lambda sid: TL[sid]["end"]
def w(sid, sub="", lead=0.12):
    for x in words.get(sid, []):
        if sub in x["text"]: return round(x["start"] - lead, 3)
    print("WARN word not found", sid, sub); return round(S(sid) + 0.3, 3)

def ph(k):
    key, i = k.split(":"); f = M[key][int(i)]["file"]
    return "file://" + EP + "/footage/" + f.split("footage/")[-1]
def vid(name, off=0.0):
    d = f"{EP}/footage/clips/{name}"; n = len([x for x in os.listdir(d) if x.endswith(".jpg")])
    return dict(dir="file://" + d, fps=30, n=n, off=off)

SC, SFX = [], []
def sfx(t, name, gain=0): SFX.append(dict(t=round(t, 3), name=name, gain=gain))
def add(a, b, html, photo=None, video=None, move="in", cls="", xf=0.0, full=False):
    SC.append(dict(start=round(a, 3), end=round(b, 3), html=html, photo=ph(photo) if photo else None,
                   video=video, move=move, cls=cls, xf=xf, full=full))
def lt(eyebrow, body, src=None):
    return f'<div class="lt"><div class="eyebrow te" data-in="{eyebrow[1]}">— {eyebrow[0]}</div>{body}</div>' + (f'<div class="src">SOURCE · {src}</div>' if src else "")
def cnt(to, t, du=1.1, pre="", suf="", cls="", size=150, frm=0, tick=True):
    if tick: sfx(t, "tick", -6)
    return f'<span class="big {cls}" style="font-size:{size}px" data-in="{t}" data-count="{frm},{to},{t},{du}" data-pre="{pre}" data-suf="{suf}">{pre}{frm}{suf}</span>'
def head(txt, t, size=76, cls=""):
    return f'<div class="head {cls}" style="font-size:{size}px" data-in="{t}">{txt}</div>'
def pill(txt, t, col="gold", size=34):
    return f'<div style="margin-top:22px" data-in="{t}"><span class="pill {col}" style="font-size:{size}px">{txt}</span></div>'
def src(x): return f'<div class="src">SOURCE · {x}</div>'
def chapter(a, b, n, title):
    sfx(a, "whoosh", -2)
    add(a, b, f'''<div class="center"><div style="font-family:IBM Plex Mono;font-size:30px;letter-spacing:.2em;color:#7b7266" data-in="{a+.05}">CHAPTER {n}</div>
 <div style="font-family:Ramabhadra;font-size:140px;margin-top:26px" data-in="{a+.2}">{title}</div>
 <div class="rule" style="width:160px;margin-top:30px;background:#9c2f26" data-draw="{a+.5},.6"></div></div>''', cls="paper", xf=0.2)
# running pocket ledger (top-right): balance rolls from frm to to at t, with a delta flash
def inr(v):
    v=int(abs(v)); x=str(v)
    if len(x)<=3: return x
    head,tail=x[:-3],x[-3:]; parts=[]
    while len(head)>2: parts.insert(0,head[-2:]); head=head[:-2]
    if head: parts.insert(0,head)
    return ",".join(parts)+","+tail
def hud(frm, to, t, label="మీ జేబు"):
    if to == frm:
        return f'<div class="hud"><div class="k">{label}</div><div class="v {"red" if to < 0 else "sage"}">{"−" if to < 0 else ""}₹{inr(to)}</div></div>'
    d = to - frm
    sfx(t, "ding" if d > 0 else "pop", -4 if d > 0 else -8)
    # colour + sign switch at t (so it never shows "−₹0" before the money moves)
    c0 = "red" if frm < 0 else ("sage" if frm > 0 else "")
    c1 = "red" if to < 0 else "sage"
    s0 = "−" if frm < 0 else ""; s1 = "−" if to < 0 else ""
    big = lambda col, sg, out_in: f'<div class="v {col}" style="position:absolute;left:30px;top:52px" {out_in}>{sg}<span data-count="{abs(frm)},{abs(to)},{t},.9" data-pre="₹">₹{inr(frm)}</span></div>'
    return (f'<div class="hud" style="min-height:170px"><div class="k">{label}</div>'
            + big(c0, s0, f'data-out="{t}"') + big(c1, s1, f'data-in="{t}"')
            + f'<div class="d {"sage" if d > 0 else "red"}" style="position:absolute;left:30px;top:122px" data-in="{t}" data-out="{t+2.2}">{"+" if d > 0 else "−"}₹{inr(d)}</div></div>')
def sub(t0):
    sfx(t0 + 1.6, "click", 0)
    return (f'<div class="sub" data-in="{t0}" data-out="{t0+4.2}"><div class="ic">₹</div><div class="tx">లెక్క నచ్చిందా?</div>'
            f'<div class="bt" data-out="{t0+1.6}">SUBSCRIBE</div></div>'
            f'<div class="sub" data-in="{t0+1.6}" data-out="{t0+4.2}" style="opacity:0"><div class="ic">₹</div><div class="tx">లెక్క నచ్చిందా?</div><div class="bt done">SUBSCRIBED ✓</div></div>')
BOX = 'position:absolute;left:160px;top:240px;width:1340px'
def chap_bounds(prev_last, first):
    return E(prev_last) + 0.2, S(first) - 0.1


# --- EP11 additions ---
# like(t0): top-centre LIKE -> LIKED + SHARE pill (needs audio/sfx/like.mp3, see sfx_extra in SKILL 16)
# Auto-fit AI clips (paste after the scene list is final): a footage scene longer than the clip's remaining
# frames is slowed up to 1.8x; anything left continues on a photo from POOL (never a frozen last frame).
def autofit(SC, POOL, MOVES=("in", "r", "out", "l")):
    extra = []; pi = 0
    for sc in SC:
        v = sc.get("video")
        if not v: continue
        d = sc["end"] - sc["start"]; avail = v["n"] / 30 - v["off"] - .05
        if d <= avail: continue
        r = min(1.8, d / avail); f2 = 30 / r; v["off"] = round(v["off"] * 30 / f2, 3); v["fps"] = round(f2, 3)
        if avail * r < d - .05:
            cut = round(sc["start"] + avail * r, 3)
            extra.append(dict(start=cut, end=sc["end"], html=sc["html"], photo=ph(POOL[pi % len(POOL)]), video=None, move=MOVES[pi % 4], cls=sc["cls"], xf=0, full=sc["full"])); pi += 1
            sc["end"] = cut
    SC += extra; SC.sort(key=lambda s: s["start"])
