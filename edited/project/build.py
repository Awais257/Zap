"""aish1: Nirvana Botanics 3-step routine (hands-only product demo, voice-over untouched).
The camera footage plays in the square (SqClip) instead of a face; info cards come from the product labels."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import plan
from plan import ov, kw, centre, build

SLUG = "aish1"
plan.setup(SLUG, fps=30)
DUR = 2397 / 30

def C(a, b, cy=0.5, z0=1.0, z1=1.04, cx=0.5, glitch=False, **k):
    """footage shot, in sync with the voice unless srcSec is given"""
    return ov("SqClip", a, b, glitch, cx=cx, cy=cy, z0=z0, z1=z1, **k)

W = lambda cy=0.5, **k: dict(cy=cy, z0=1.0, z1=1.05, **k)          # wide
P = lambda cy=0.5, z=1.2, **k: dict(cy=cy, z0=z, z1=z + 0.05, **k)  # punch-in

def clip(sid, a, b, fr, extra=(), glitch=False):
    return (sid, a, b, None, lambda a, b: [C(a, b, glitch=glitch, **fr)] + [f(a, b) for f in extra])

S = [
    # ---- hook: the three products, then a 3-shot montage
    ("H0", 0.00, 1.60, None, lambda a, b: [C(a, b, cy=0.55, z0=1.0, z1=1.07, srcSec=77.3, fit=0.7),
        ov("SqHook", a, b, kicker="only", title=["3 STEPS", "for clear skin"], hi="3", inAt=0.0, titleAt=0.12)]),
    clip("H1", 1.60, 2.50, P(0.5, 1.15, srcSec=11.0), [lambda a, b: kw(a, b, a + 0.05, ("serif", "cleanse"), y=900)]),
    clip("H2", 2.50, 3.40, P(0.55, 1.15, srcSec=36.0), [lambda a, b: kw(a, b, a + 0.05, ("serif", "repair"), y=900)]),
    clip("H3", 3.40, 4.30, P(0.55, 1.1, srcSec=56.2), [lambda a, b: kw(a, b, a + 0.05, ("serif", "protect"), y=900)]),
    # ---- intro (in sync)
    clip("F1", 4.30, 5.70, W(0.5)),
    clip("F2", 5.70, 7.20, P(0.5, 1.15), [lambda a, b: centre(a, b, "3 steps", 5.85, size=230)]),
    clip("F3", 7.20, 8.60, W(0.55)),
    clip("F4", 8.60, 9.867, P(0.55, 1.15)),
    # ---- step 1: Mandelic Refresh cleanser
    clip("C1", 9.867, 11.40, W(0.55), [lambda a, b: ov("SqStepTag", a, b, n=1, label="CLEANSE", name="Mandelic Refresh", inAt=a + 0.1)], glitch=True),
    clip("C2", 11.40, 12.90, dict(cx=0.46, cy=0.42, z0=1.35, z1=1.45)),
    ("C3", 12.90, 15.50, None, lambda a, b: [ov("SqChecklist", a, b, title="// mandelic refresh", items=["Mandelic Acid 3%", "Vitamin B3 + B5", "pH balanced"],
        titleAt=12.95, firstAt=13.20, secondAt=13.85, thirdAt=14.50)]),
    clip("C4", 15.50, 17.00, W(0.45)),
    clip("C5", 17.00, 18.40, P(0.55, 1.25), [lambda a, b: kw(a, b, a + 0.15, ("serif", "gel cleanser"), y=900)]),
    clip("C6", 18.40, 19.40, W(0.5)),
    clip("C7", 19.40, 20.90, W(0.62)),
    ("C8", 20.90, 22.40, None, lambda a, b: [ov("SqChipWall", a, b, header="made for", items=["Acne control", "Refined pores", "Brighter skin"], headerAt=20.92,
        firstAt=21.10, secondAt=21.45, thirdAt=21.80, fourthAt=99, fifthAt=99, sixthAt=99, seventhAt=99, eighthAt=99)]),
    clip("C9", 22.40, 23.90, P(0.62, 1.2)),
    clip("C10", 23.90, 25.40, W(0.6), [lambda a, b: centre(a, b, "lather", 24.05, size=240)]),
    clip("C11", 25.40, 26.90, P(0.6, 1.18)),
    clip("C12", 26.90, 28.533, W(0.6)),
    clip("C13", 28.533, 30.633, P(0.6, 1.15, z1=1.25) if False else dict(cy=0.6, z0=1.12, z1=1.25)),
    clip("C14", 30.633, 32.20, W(0.55)),
    clip("C15", 32.20, 33.40, dict(cx=0.46, cy=0.42, z0=1.3, z1=1.36)),
    clip("C16", 33.40, 34.40, W(0.55)),
    # ---- step 2: Barrier Boost serum
    clip("S1", 34.40, 35.90, W(0.55), [lambda a, b: ov("SqStepTag", a, b, n=2, label="REPAIR", name="Barrier Boost", inAt=a + 0.1)], glitch=True),
    clip("S2", 35.90, 37.40, dict(cx=0.45, cy=0.55, z0=1.4, z1=1.5)),
    ("S3", 37.40, 40.00, None, lambda a, b: [ov("SqKinetic", a, b, lines=[
        {"text": "Ceramides", "at": 37.55, "size": 130}, {"text": "Peptides", "at": 38.15, "size": 130}, {"text": "Cica", "at": 38.75, "size": 130},
        {"text": "skin barrier repair serum", "at": 39.30, "size": 70, "role": "serif"}])]),
    clip("S4", 40.00, 41.067, W(0.5)),
    clip("S5", 41.067, 42.60, W(0.4)),
    clip("S6", 42.60, 44.00, dict(cy=0.35, z0=1.28, z1=1.36)),
    clip("S7", 44.00, 44.90, W(0.42)),
    clip("S8", 44.90, 46.667, W(0.5)),
    clip("S9", 46.667, 48.20, P(0.55, 1.2)),
    clip("S10", 48.20, 49.70, W(0.5), [lambda a, b: centre(a, b, "barrier", 48.35, size=220)]),
    clip("S11", 49.70, 51.20, P(0.5, 1.18)),
    clip("S12", 51.20, 52.60, W(0.55)),
    clip("S13", 52.60, 54.00, P(0.6, 1.25), [lambda a, b: kw(a, b, a + 0.12, ("serif", "Barrier Boost"), y=900)]),
    clip("S14", 54.00, 55.067, W(0.55)),
    # ---- step 3: Sunslay SPF 50
    clip("P1", 55.067, 56.60, W(0.55), [lambda a, b: ov("SqStepTag", a, b, n=3, label="PROTECT", name="Sunslay SPF 50", inAt=a + 0.1)], glitch=True),
    clip("P2", 56.60, 58.00, dict(cx=0.5, cy=0.45, z0=1.4, z1=1.5)),
    ("P3", 58.00, 60.40, None, lambda a, b: [ov("SqSpec", a, b, label="Sunslay sunscreen", unit="SPF", value=50, countAt=58.15, stopAt=58.95,
        chips=["PA+++", "UVA", "UVB"], chipsAt=59.15, sub="lightweight sunscreen fluid", subAt=59.65)]),
    clip("P4", 60.40, 61.90, W(0.45)),
    clip("P5", 61.90, 63.667, P(0.45, 1.2)),
    clip("P6", 63.667, 64.567, P(0.5, 1.2)),
    clip("P7", 64.567, 66.10, W(0.58), [lambda a, b: kw(a, b, a + 0.12, ("serif", "lightweight fluid"), y=930)]),
    ("P8", 66.10, 69.033, None, lambda a, b: [ov("SqBubbles", a, b, header="with", headerAt=66.12, items=["Ceramides", "Centella", "Glutathione"],
        firstAt=66.40, secondAt=66.95, thirdAt=67.50, footer="for all skin types", footerAt=68.05)]),
    clip("P9", 69.033, 70.50, W(0.55)),
    clip("P10", 70.50, 72.00, P(0.55, 1.2)),
    clip("P11", 72.00, 73.167, W(0.55)),
    clip("P12", 73.167, 74.70, P(0.55, 1.2)),
    clip("P13", 74.70, 76.00, W(0.55), [lambda a, b: centre(a, b, "invisible", 74.85, size=185)]),
    # ---- the code
    ("E1", 76.00, DUR, None, lambda a, b: [C(a, b, glitch=True, cy=0.5, z0=1.0, z1=1.06, srcSec=77.0, rate=0.74, fit=0.72),
        ov("SqCoupon", a, b, kicker="USE MY CODE", code="AISH05", sub="for extra discount", inAt=76.15, codeAt=76.55, subAt=77.0, brand="NIRVANA BOTANICS")]),
]

segs = build(SLUG, "Nirvana Botanics 3-step routine", DUR, S)

# ---- extra sounds for the product blocks (the kit's recipe doesn't know them)
rec = json.loads((ROOT / "work" / SLUG / "sfx.json").read_text())
E = "public/sfx/"
add = lambda f, at, v, why: rec["sfx"].append({"file": E + f, "at": round(max(0.0, at), 3), "volume": v, "why": why})
for s in segs:
    for o in s["overlays"]:
        c, pr = o["component"], o["props"]
        if c == "SqHook":
            add("whoosh_fast.wav", pr["titleAt"] - 0.05, 0.08, "hook title"); add("slam.wav", pr["titleAt"] + 0.2, 0.07, "hook lands")
        elif c == "SqStepTag":
            add("pop.wav", pr["inAt"], 0.06, "step badge"); add("whoosh_soft.wav", pr["inAt"] + 0.2, 0.04, "product name")
        elif c == "SqSpec":
            f0, f1 = pr["countAt"], pr["stopAt"]
            for k in range(1, 13): add("tick.wav", f0 + (f1 - f0) * (1 - (1 - k / 13) ** (1 / 3)), 0.03, "counter tick")
            add("pop.wav", f1, 0.06, "count lands")
            for i in range(len(pr["chips"])): add("pop.wav", pr["chipsAt"] + i * 0.14, 0.045, "chip")
        elif c == "SqBubbles":
            for k in ("firstAt", "secondAt", "thirdAt"): add("pop.wav", pr[k] - 0.03, 0.05, "bubble")
        elif c == "SqKinetic":
            for l in pr["lines"]: add("pop.wav", l["at"] - 0.03, 0.045, "line")
        elif c == "SqKeyword":
            add("whoosh_soft.wav", pr["inAt"] - 0.05, 0.03, "keyword")
        elif c == "SqCoupon":
            add("rise.wav", pr["codeAt"] - 1.3, 0.06, "riser into the code"); add("slam.wav", pr["codeAt"] + 0.15, 0.09, "code stamps")
            add("swipe.wav", pr["inAt"], 0.05, "ticket rises"); add("pop.wav", pr["subAt"], 0.04, "sub line")
        elif c == "SqClip" and s["id"] in ("C2", "S2", "P2", "S6", "C15"):
            add("whoosh_soft.wav", o["start"] - 0.05, 0.05, "zoom onto the label")
rec["sfx"].sort(key=lambda e: e["at"])
(ROOT / "work" / SLUG / "sfx.json").write_text(json.dumps(rec, indent=1))
print("sounds total", len(rec["sfx"]))
