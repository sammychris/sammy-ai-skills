#!/usr/bin/env python3
"""Measure faces with open-source face recognition (InsightFace / ArcFace, buffalo_l model).

Each face becomes 512 numbers. Two faces are compared with cosine similarity:
  ~0.0-0.20  different people
  0.30+      too close: the model may treat them as one person
  0.45+      the same person (a duplicate / borrowed face)
Thresholds live in slots.json -> rules (too_close_face, same_face). Measured on our own noir renders:
different people scored 0.03-0.13; the Henchman's rendered face against the Deadpan One's sheet scored 0.56-0.61.

usage:
  face_check.py refs     NAME=sheet.png NAME=sheet.png ...                 # every pair of characters
  face_check.py picture  new.png  NAME=sheet.png NAME=sheet.png ...          # is a new character picture safe to use?
  face_check.py video    clip.mp4 NAME=sheet.png ... [--every 0.5] [--out dir]   # find duplicate / borrowed faces in a render
First run downloads the model (~280 MB) to ~/.insightface.
Install once: pip install --break-system-packages insightface onnxruntime opencv-python-headless
"""
import sys, os, json, subprocess, tempfile
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, "slots.json")))["rules"]
CLOSE, SAME = RULES["too_close_face"], RULES["same_face"]
_app = None

def app():
    global _app
    if _app is None:
        from insightface.app import FaceAnalysis
        _app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"], allowed_modules=["detection", "recognition"])
        _app.prepare(ctx_id=-1, det_size=(640, 640), det_thresh=0.35)
    return _app

def faces(img):
    fs = app().get(img)
    return sorted(fs, key=lambda f: -(f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1]))

def ref_embedding(path):
    """A sheet may hold several views: average the three biggest faces."""
    img = cv2.imread(path)
    if img is None: raise SystemExit(f"cannot read {path}")
    fs = faces(img)
    if not fs: raise SystemExit(f"no face found in {path}")
    e = np.mean([f.normed_embedding for f in fs[:3]], axis=0)
    return e / np.linalg.norm(e)

def verdict(s):
    return "SAME PERSON" if s >= SAME else ("TOO CLOSE" if s >= CLOSE else "different")

def parse_refs(args):
    refs = {}
    for a in args:
        if "=" not in a: raise SystemExit(f"refs must be NAME=path, got {a}")
        n, p = a.split("=", 1); refs[n] = ref_embedding(p)
    return refs

def main():
    if len(sys.argv) < 3: print(__doc__); return
    mode = sys.argv[1]
    if mode == "refs":
        refs = parse_refs(sys.argv[2:]); names = list(refs)
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                s = float(refs[a] @ refs[b]); print(f"  {s:5.2f}  {verdict(s):12} {a}  vs  {b}")
    elif mode == "picture":
        new = ref_embedding(sys.argv[2]); refs = parse_refs(sys.argv[3:]); worst = 0
        for n, e in refs.items():
            s = float(new @ e); worst = max(worst, s); print(f"  {s:5.2f}  {verdict(s):12} new picture  vs  {n}")
        print("RESULT:", "SAFE TO USE" if worst < CLOSE else ("REJECT - remake the picture" if worst >= SAME else "RISKY - change the look further"))
    elif mode == "video":
        clip = sys.argv[2]; rest = sys.argv[3:]
        every = float(rest[rest.index("--every") + 1]) if "--every" in rest else 0.5
        out = rest[rest.index("--out") + 1] if "--out" in rest else os.path.splitext(clip)[0] + "-faces"
        rest = [r for i, r in enumerate(rest) if r not in ("--every", "--out") and (i == 0 or rest[i - 1] not in ("--every", "--out"))]
        refs = parse_refs(rest); os.makedirs(out, exist_ok=True)
        tmp = tempfile.mkdtemp()
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-vf", f"fps=1/{every}", os.path.join(tmp, "f%05d.png")], check=True)
        frames = sorted(os.listdir(tmp)); dups, borrowed, crops, seen = [], [], [], []
        for k, fn in enumerate(frames):
            t = (k + 0.5) * every
            img = cv2.imread(os.path.join(tmp, fn)); fs = faces(img)
            matches = []
            for f in fs:
                sims = {n: float(f.normed_embedding @ e) for n, e in refs.items()}
                best = max(sims, key=sims.get); matches.append((best, sims[best], f))
            for n in refs:
                hits = [m for m in matches if m[0] == n and m[1] >= SAME]
                if len(hits) >= 2:
                    dups.append((t, n, [round(h[1], 2) for h in hits]))
                    for h in hits:
                        x1, y1, x2, y2 = [int(v) for v in h[2].bbox]
                        crop = img[max(0, y1):y2, max(0, x1):x2]
                        if crop.size:
                            p = os.path.join(out, f"dup_{t:06.2f}_{n.replace(' ', '_')}_{h[1]:.2f}.png"); cv2.imwrite(p, crop); crops.append(p)
            for n, s, f in matches:
                if CLOSE <= s < SAME: borrowed.append((t, n, round(s, 2)))
                if s >= SAME: seen.append((t, n))
            line = "  ".join(f"{n}:{s:.2f}" for n, s, _ in matches) or "no faces"
            print(f"{t:6.1f}s  {line}")
        print("\nWHO IS ON SCREEN (face matches a character at 0.45+). Compare with the shot plan:")
        print("  a character's face in a shot where he should NOT be = a borrowed face (another person wearing his face)")
        for n in refs:
            ts = sorted({t for t, m in seen if m == n}); spans = []
            for t in ts:
                if spans and t - spans[-1][1] <= every * 1.01: spans[-1][1] = t
                else: spans.append([t, t])
            print(f"  {n:14} " + (", ".join(f"{a:.1f}-{b:.1f}s" if b > a else f"{a:.1f}s" for a, b in spans) or "never clearly seen"))
        print("\nDUPLICATES (two faces in one frame = the same character):")
        for t, n, s in dups: print(f"  {t:6.1f}s  {n} appears {len(s)} times  {s}")
        if not dups: print("  none")
        print("\nTOO CLOSE (a face half-borrowed from a character, 0.30-0.45):")
        for t, n, s in borrowed: print(f"  {t:6.1f}s  looks partly like {n}  ({s})")
        if not borrowed: print("  none")
        if crops: print(f"\nface crops of duplicates saved in {out}")
    else:
        print(__doc__)

if __name__ == "__main__":
    main()
