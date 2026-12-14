"""aish3: full 9:16 reel in the creator's reference style (pink brush titles, typed caption boxes, hook banner,
yellow grid end card), footage graded brighter/warmer, zoom in / zoom out between shots. Voice is enhanced separately."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import plan
from plan import ov, build

SLUG = "aish3"
plan.setup(SLUG, fps=30)
DUR = 2397 / 30

# product title bands and captions: (start, end, text); captions type on at start
TITLES = [(9.867, 34.40, "Mandelic Refresh"), (34.40, 55.067, "Barrier Boost serum"), (55.067, 76.00, "Sunslay SPF 50")]
CAPS = [
    (4.50, 9.80, "cleanse → repair → protect"),
    (11.00, 17.00, "mandelic acid 3% + vitamin B3 & B5"),
    (17.20, 23.00, "gel cleanser\npH balanced"),
    (23.20, 34.30, "made for acne control\nrefined pores, brighter skin"),
    (35.20, 41.00, "ceramides + peptides + cica"),
    (41.20, 48.00, "skin barrier strengthening\n& repairing serum"),
    (48.20, 55.00, "step 2: Barrier Boost"),
    (55.90, 61.50, "SPF 50 PA+++\nUVA + UVB protection"),
    (61.70, 68.50, "lightweight sunscreen fluid\nceramides, centella, glutathione"),
    (68.70, 75.95, "invisible shield technology\nfor all skin types"),
]
HOOK = (0.00, 4.30, "my 3-step routine\nfor clear skin\nNirvana Botanics")

def clip(a, b, cy=0.5, z0=1.0, z1=1.04, cx=0.5, **k):
    return ov("SqClip", a, b, cx=cx, cy=cy, z0=z0, z1=z1, **k)

# shots: (id, start, end, framing) — wide (zoomed out) and punch-in alternate; label close-ups ease in fast
W = lambda cy=0.5: dict(cy=cy, z0=1.08, z1=1.0)                    # zoom OUT across the shot
P = lambda cy=0.5, z=1.22: dict(cy=cy, z0=z - 0.1, z1=z)           # zoom IN across the shot
L = lambda cx, cy, z=1.45: dict(cx=cx, cy=cy, z0=1.0, z1=z, zDur=0.7)  # snap-zoom onto a label
SH = [
    ("H0", 0.00, 1.60, dict(cy=0.5, z0=1.0, z1=1.06, srcSec=77.3)),
    ("H1", 1.60, 2.50, dict(cy=0.5, z0=1.1, z1=1.18, srcSec=11.0)),
    ("H2", 2.50, 3.40, dict(cy=0.55, z0=1.1, z1=1.18, srcSec=36.0)),
    ("H3", 3.40, 4.30, dict(cy=0.55, z0=1.05, z1=1.12, srcSec=56.2)),
    ("F1", 4.30, 5.70, W(0.5)), ("F2", 5.70, 7.20, P(0.5)), ("F3", 7.20, 8.60, W(0.55)), ("F4", 8.60, 9.867, P(0.55)),
    ("C1", 9.867, 11.40, W(0.55)), ("C2", 11.40, 12.90, L(0.46, 0.42)), ("C3", 12.90, 14.133, W(0.5)), ("C4", 14.133, 15.50, P(0.45)),
    ("C5", 15.50, 17.00, W(0.45)), ("C6", 17.00, 18.40, P(0.55, 1.28)), ("C7", 18.40, 19.40, W(0.5)), ("C8", 19.40, 20.90, P(0.62)),
    ("C9", 20.90, 22.40, W(0.62)), ("C10", 22.40, 23.90, P(0.62)), ("C11", 23.90, 25.40, W(0.6)), ("C12", 25.40, 26.90, P(0.6)),
    ("C13", 26.90, 28.533, W(0.6)), ("C14", 28.533, 30.633, P(0.6, 1.2)), ("C15", 30.633, 32.20, W(0.55)), ("C16", 32.20, 33.40, L(0.46, 0.42, 1.35)),
    ("C17", 33.40, 34.40, W(0.55)),
    ("S1", 34.40, 35.90, W(0.55)), ("S2", 35.90, 37.40, L(0.45, 0.55, 1.5)), ("S3", 37.40, 39.00, W(0.5)), ("S4", 39.00, 41.067, P(0.5)),
    ("S5", 41.067, 42.60, W(0.4)), ("S6", 42.60, 44.00, L(0.5, 0.35, 1.32)), ("S7", 44.00, 44.90, W(0.42)), ("S8", 44.90, 46.667, W(0.5)),
    ("S9", 46.667, 48.20, P(0.55)), ("S10", 48.20, 49.70, W(0.5)), ("S11", 49.70, 51.20, P(0.5)), ("S12", 51.20, 52.60, W(0.55)),
    ("S13", 52.60, 54.00, P(0.6, 1.25)), ("S14", 54.00, 55.067, W(0.55)),
    ("P1", 55.067, 56.60, W(0.55)), ("P2", 56.60, 58.00, L(0.5, 0.45, 1.5)), ("P3", 58.00, 59.20, W(0.55)), ("P4", 59.20, 60.40, P(0.55)),
    ("P5", 60.40, 61.90, W(0.45)), ("P6", 61.90, 63.667, P(0.45)), ("P7", 63.667, 64.567, P(0.5, 1.25)), ("P8", 64.567, 66.10, W(0.58)),
    ("P9", 66.10, 67.60, P(0.58)), ("P10", 67.60, 69.033, W(0.58)), ("P11", 69.033, 70.50, W(0.55)), ("P12", 70.50, 72.00, P(0.55)),
    ("P13", 72.00, 73.167, W(0.55)), ("P14", 73.167, 74.70, P(0.55)), ("P15", 74.70, 76.00, W(0.55)),
    ("E1", 76.00, DUR, dict(cy=0.5, z0=1.0, z1=1.08, srcSec=77.0, rate=0.74)),
]

def active(a, b):
    """text overlays alive in shot [a, b]: each keeps its absolute inAt (negative after localising = already typed)"""
    o = []
    s, e, txt = HOOK
    if a < e and b > s: o.append(ov("RfHook", a, b, text=txt, inAt=s + 0.05))
    for s, e, txt in TITLES:
        if a < e and b > s: o.append(ov("RfTitle", a, b, text=txt, inAt=s + 0.03))
    for s, e, txt in CAPS:
        if a < e - 1e-6 and b > s:
            o.append(ov("RfCaption", max(a, s), min(b, e), text=txt, inAt=s))
    return o

S = [(sid, a, b, None, (lambda fr: lambda a, b: [clip(a, b, **fr)] + active(a, b))(fr)) for sid, a, b, fr in SH[:-1]]
S.append(("E1", 76.00, DUR, None, lambda a, b: [clip(a, b, **SH[-1][3]),
          ov("RfEndCard", a, b, inAt=76.15, lines=[{"text": "use my code", "size": 96}, {"text": "AISH05", "size": 190}, {"text": "for extra discount", "size": 86}])]))

segs = build(SLUG, "Nirvana Botanics 3-step routine (reference style)", DUR, S)

pp = ROOT / "src/reels" / SLUG / "editPlan.json"
pj = json.loads(pp.read_text()); pj["meta"]["sqFull"] = True; pj["meta"]["sqCam"] = "none"
pp.write_text(json.dumps(pj, indent=1, ensure_ascii=False))

# sounds in the reference's manner: a sparkle when a product title appears, a pop + keyboard taps when a caption types on
E = "public/sfx/"; ev = []
add = lambda f, at, v, why: ev.append({"file": E + f, "at": round(max(0.0, at), 3), "volume": v, "why": why})
def taps(at, text, cps, vol=0.03):
    n = len(text.replace("\n", ""))
    for i in range(0, n, 2): add(f"key_{i // 2 % 3 + 1}.wav", at + i / cps, vol, "typing")
s, e, txt = HOOK
add("swipe.wav", s + 0.02, 0.06, "hook banner wipes in"); add("pop.wav", s + 0.15, 0.06, "star sticker"); taps(s + 0.15, txt, 38, 0.035)
add("sparkle.wav", s + 0.5, 0.05, "hook sparkle")
for s, e, txt in TITLES: add("sparkle.wav", s + 0.03, 0.07, "title: " + txt); add("pop.wav", s + 0.03, 0.06, "title pops")
for s, e, txt in CAPS: add("pop.wav", s + 0.08, 0.055, "caption tick"); taps(s + 0.18, txt, 30)
for sid, a, b, fr in SH:
    if fr.get("zDur"): add("whoosh_soft.wav", a - 0.05, 0.05, "snap zoom onto the label")
    elif a > 0 and fr["z1"] > fr["z0"] and sid[0] != "H": add("whoosh_soft.wav", a - 0.05, 0.025, "zoom in")
for a in (1.6, 2.5, 3.4, 4.3): add("whoosh_fast.wav", a - 0.08, 0.05, "hook montage cut")
add("swipe.wav", 76.12, 0.06, "end card"); add("sparkle.wav", 76.3, 0.07, "sparkles")
for i, txt in enumerate(["use my code", "AISH05", "for extra discount"]):
    at = 76.3 + sum(len(x) / 34 + 0.08 for x in ["use my code", "AISH05", "for extra discount"][:i]); taps(at, txt, 34, 0.04)
add("slam.wav", 76.3 + len("use my code") / 34 + 0.08 + 0.2, 0.06, "code lands")
ev.sort(key=lambda x: x["at"])
(ROOT / "work" / SLUG / "sfx.json").write_text(json.dumps({"note": "aish3 reference-style sounds", "sfx": ev}, indent=1))
print("sounds", len(ev))
