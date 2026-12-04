#!/usr/bin/env python3
"""Face bank: one generated sheet of 16 faces -> numbered faces we cast from forever.

  bank.py prompt  --bank men.json --kind men [--cast leads.json] [--style "..."] [--seed 3]
        writes 16 face cards that differ from each other AND from the leads, prints ONE image prompt
        (a 4x4 grid) for ChatGPT. Sammy generates it once.
  bank.py ingest  sheet.png --bank men.json "LEAD NAME=lead-sheet.png" ...
        cuts the grid into 16 faces (bank-01.png ...), measures each face against the leads and
        against each other, marks SAFE / RISKY / REJECT, saves a numbered contact sheet.
  bank.py list    --bank men.json
  bank.py use 7   --bank men.json --as "THE BOSS" --project "Nemesis" [--changes "bald, round glasses, rags"]
        records the casting, warns if face 7 already plays someone else in the same project,
        prints the PICTURES line for the Seedance prompt.
"""
import argparse, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cast  # slots, believable random cards, scoring

FACE_SLOTS = ["age", "build", "head_hair", "hair_colour", "facial_hair", "eyes", "face_shape", "nose", "skin", "origin", "mark"]
SIGNATURE = ["facial_hair", "head_hair"]
KIDS_AGE = ["about six years old", "about nine years old", "about twelve years old", "about fifteen years old"]

def face_score(a, b):
    tot = 0.0
    for s in FACE_SLOTS:
        if s == "facial_hair" and "man" not in (a.get("sex"), b.get("sex")): continue
        tot += cast.SLOTS[s]["weight"] * cast.slot_diff(s, a["look"][s], b["look"][s]) if a["look"][s] in cast.SLOTS[s]["options"] and b["look"][s] in cast.SLOTS[s]["options"] else (cast.SLOTS[s]["weight"] if a["look"][s] != b["look"][s] else 0)
    return tot

def face_line(c):
    L = c["look"]; kind = c["sex"]
    who = {"man": "man", "woman": "woman", "child": "child"}[kind]
    age = L["age"] if kind != "child" else L["age"]
    hair = L["head_hair"] if L["hair_colour"] in ("none",) else f"{L['hair_colour']} {L['head_hair']}"
    if L["head_hair"] == "shaved to stubble": hair = f"head shaved to {L['hair_colour']} stubble"
    first = f"{L['origin']} {who} {age}"
    if kind == "woman": first = first.replace("in his", "in her")
    bits = [first, L["build"], L["skin"], L["face_shape"], L["nose"], hair]
    if kind == "man": bits.append(L["facial_hair"])
    if L["eyes"] != "no glasses": bits.append(L["eyes"])
    if L["mark"] != "no special mark": bits.append(L["mark"])
    return ", ".join(bits)

NATURAL_EYES = ["no glasses", "no glasses", "heavy-lidded sleepy eyes", "wide bulging eyes"]
NATURAL_MARKS = ["no special mark", "no special mark", "heavy freckles", "big sticking-out ears", "a gap between the front teeth", "a large mole on the cheek", "a long scar across one cheek"]
YOUNG = ("in his twenties", "in his thirties", "in his forties")

def naturalise(c, rng):
    """Bank faces are plain, believable people. Props (glasses, eyepatch, monocle, tattoos) are added later in the video prompt."""
    L = c["look"]
    L["eyes"] = rng.choice(NATURAL_EYES)
    L["mark"] = rng.choice(NATURAL_MARKS + (["tribal marks on the cheeks"] if L["origin"] == "West African" else []))
    light = L["origin"] in ("Northern European", "Eastern European")
    if L["age"] in YOUNG:
        L["hair_colour"] = rng.choice(["jet-black", "dark brown"] + (["blond", "red"] if light else []))
        if L["facial_hair"] == "long grey beard": L["facial_hair"] = "full beard"
    elif L["age"] == "in his fifties":
        L["hair_colour"] = rng.choice(["salt-and-pepper", "dark brown", "jet-black"])
    else:
        L["hair_colour"] = rng.choice(["grey", "snow-white", "salt-and-pepper"])
    if L["head_hair"] == "braids" and L["origin"] not in ("West African", "East African", "Caribbean"):
        L["head_hair"] = rng.choice(["short curly hair", "wild messy hair", "long hair to the shoulders"])
    if L["head_hair"] == "tall afro" and L["origin"] not in ("West African", "East African", "Caribbean", "Latin American"):
        L["head_hair"] = "short curly hair"
    if L["facial_hair"] == "long grey beard" and L["age"] not in ("in his sixties", "in his seventies"): L["facial_hair"] = "full beard"
    if L["mark"] == "heavy freckles" and L["skin"] not in ("light skin", "very pale skin"): L["mark"] = "no special mark"
    if L["head_hair"] == "completely bald": L["hair_colour"] = "none"
    return c

def make_cards(kind, leads, rng, n=16):
    cards, tries = [], 0
    origins = list(cast.ORIGINS); rng.shuffle(origins)
    while len(cards) < n and tries < 200000:
        tries += 1
        org = origins[len(cards) % len(origins)]   # spread the faces across the world
        c = naturalise(cast.random_card(rng, {"origin": org}, sex="woman" if kind == "women" else "man"), rng)
        c["sex"] = {"men": "man", "women": "woman", "children": "child"}[kind]
        if kind == "children":
            c["look"]["age"] = rng.choice(KIDS_AGE); c["look"]["facial_hair"] = "clean-shaven"
            c["look"]["build"] = rng.choice(["tiny and bony", "thin and wiry", "average", "heavyset"])
            if c["look"]["head_hair"] in ("completely bald", "receding hairline with a combover"): continue
            c["look"]["hair_colour"] = rng.choice(["jet-black", "dark brown", "blond", "red"])
        if kind == "women" and c["look"]["head_hair"] in ("completely bald", "receding hairline with a combover", "shaved to stubble"): continue
        # never share a signature with a lead of the same sex; stay far from leads overall
        bad = False
        for l in leads:
            if l.get("sex", "man") == c["sex"] and any(c["look"][s] == l["look"][s] for s in SIGNATURE): bad = True; break
            if face_score(c, l) < 10: bad = True; break
        if bad: continue
        if all(face_score(c, o) >= 9 and sum(c["look"][s] != o["look"][s] for s in ("head_hair", "facial_hair", "age", "build")) >= 2 for o in cards):
            cards.append(c)
    return cards

def cmd_prompt(a):
    rng = random.Random(a.seed)
    leads = list(json.load(open(a.cast))["characters"].values()) if a.cast else []
    cards = make_cards(a.kind, leads, rng)
    if len(cards) < 16: raise SystemExit("could not make 16 different faces; loosen the rules")
    noun = {"men": "men", "women": "women", "children": "children"}[a.kind]
    rows = []
    for i, c in enumerate(cards):
        r, col = divmod(i, 4)
        rows.append(f"Row {r+1}, picture {col+1}: {face_line(c)}.")
    style = a.style or "Black and white film-noir photograph, hard light from the left, deep shadows, film grain"
    prompt = (f"A casting sheet: a 4 by 4 grid of 16 head-and-shoulders portraits of 16 completely different {noun}, "
              "one person per square, all the same size, separated by thin white lines. "
              "Every person faces the camera with a neutral expression, against the same plain mid-grey background, "
              "bare-headed, wearing a plain dark collarless shirt. "
              f"{style}. Each face must be clearly different from every other face. No text, no numbers, no labels.\n"
              + "\n".join(rows))
    bank = {"kind": a.kind, "style": style, "faces": {f"{i+1:02d}": {"card": c, "face": face_line(c), "status": "not made yet", "cast": []} for i, c in enumerate(cards)}}
    json.dump(bank, open(a.bank, "w"), indent=1, ensure_ascii=False)
    print("IMAGE PROMPT (paste into ChatGPT, make it as large as it allows):\n")
    print(prompt)
    print(f"\nsaved the 16 face cards to {a.bank}. Numbers run left to right, top to bottom.")

def find_cuts(gray, axis, n=4):
    import numpy as np
    prof = gray.mean(axis=axis)
    L = len(prof); cuts = [0]
    for k in range(1, n):
        exp = int(L * k / n); w = max(4, L // 20)
        seg = prof[exp - w: exp + w]
        cuts.append(exp - w + int(seg.argmax()) if seg.max() > prof.mean() + 25 else exp)
    cuts.append(L); return cuts

def cmd_ingest(a):
    import cv2, numpy as np, face_check
    bank = json.load(open(a.bank)); outdir = os.path.dirname(os.path.abspath(a.bank))
    img = cv2.imread(a.sheet); g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ys, xs = find_cuts(g, 1), find_cuts(g, 0)
    leads = face_check.parse_refs(a.leads)
    embs, tiles = {}, []
    for r in range(4):
        for c in range(4):
            num = f"{r*4+c+1:02d}"
            y1, y2, x1, x2 = ys[r], ys[r+1], xs[c], xs[c+1]
            pad = max(3, (x2 - x1) // 60)
            tile = img[y1+pad:y2-pad, x1+pad:x2-pad]
            tile = cv2.resize(tile, (tile.shape[1]*2, tile.shape[0]*2), interpolation=cv2.INTER_LANCZOS4)
            p = os.path.join(outdir, f"{bank['kind']}-{num}.png"); cv2.imwrite(p, tile)
            fs = face_check.faces(tile)
            f = bank["faces"][num]; f["file"] = os.path.basename(p)
            if not fs: f["status"] = "NO FACE FOUND"; continue
            e = fs[0].normed_embedding; embs[num] = e
            f["vs_leads"] = {n: round(float(e @ le), 2) for n, le in leads.items()}
            tiles.append((num, tile))
    nums = list(embs)
    for n in nums:
        f = bank["faces"][n]
        twin = max(((float(embs[n] @ embs[m]), m) for m in nums if m != n), default=(0, None))
        f["closest_in_bank"] = [twin[1], round(twin[0], 2)]
        worst = max(f["vs_leads"].values()) if f.get("vs_leads") else 0
        f["status"] = "SAFE" if worst < face_check.CLOSE else ("REJECT" if worst >= face_check.SAME else "RISKY")
        if f["status"] != "REJECT" and twin[0] >= face_check.SAME and twin[1] < n:
            f["status"] = f"TWIN-{twin[1]}"   # same face as an earlier number: keep only the first
    json.dump(bank, open(a.bank, "w"), indent=1, ensure_ascii=False)
    # numbered contact sheet
    th = []
    for num, t in tiles:
        t = cv2.resize(t, (240, int(240 * t.shape[0] / t.shape[1])))
        st = bank["faces"][num]["status"]; col = (0, 200, 0) if st == "SAFE" else ((0, 160, 255) if st == "RISKY" else (0, 0, 255))
        cv2.putText(t, f"#{num} {st}", (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, col, 2); th.append(t)
    h = max(t.shape[0] for t in th); th = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in th]
    while len(th) % 4: th.append(np.zeros_like(th[0]))
    grid = np.vstack([np.hstack(th[i:i+4]) for i in range(0, len(th), 4)])
    cs = os.path.join(outdir, f"{bank['kind']}-numbered.png"); cv2.imwrite(cs, grid)
    for n in sorted(bank["faces"]):
        f = bank["faces"][n]
        print(f"#{n} {f['status']:7} leads {f.get('vs_leads', {})}  closest in bank {f.get('closest_in_bank')}")
    print(f"numbered sheet: {cs}")

def cmd_list(a):
    bank = json.load(open(a.bank))
    for n, f in sorted(bank["faces"].items()):
        used = "; ".join(f"{c['as']} ({c['project']})" for c in f["cast"]) or "unused"
        print(f"#{n} {f['status']:7} {f['face']}  -> {used}")

def cmd_use(a):
    bank = json.load(open(a.bank)); n = f"{int(a.number):02d}"; f = bank["faces"][n]
    if f["status"] in ("REJECT", "NO FACE FOUND") or f["status"].startswith("TWIN"): raise SystemExit(f"#{n} is {f['status']}; pick another face")
    clash = [c for c in f["cast"] if c["project"] == a.project and c["as"] != a.ref_as]
    if clash: print(f"WARNING: #{n} already plays {clash[0]['as']} in {a.project}. Two roles from one face look like brothers. Pick another number.")
    f["cast"] = [c for c in f["cast"] if not (c["project"] == a.project and c["as"] == a.ref_as)]
    f["cast"].append({"as": a.ref_as, "project": a.project, "changes": a.changes or ""})
    json.dump(bank, open(a.bank, "w"), indent=1, ensure_ascii=False)
    line = f"Image N ({f.get('file', bank['kind'] + '-' + n)}) = {a.ref_as} (use his face only)"
    if bank["kind"] == "women": line = line.replace("his face", "her face")
    print("PICTURES line:\n" + line + (f"; in this film: {a.changes}." if a.changes else "."))
    if f["status"] == "RISKY": print("note: this face measured RISKY against a lead; give him strong visible changes (hair, facial hair, glasses).")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["prompt", "ingest", "list", "use"])
    ap.add_argument("arg", nargs="?"); ap.add_argument("leads", nargs="*")
    ap.add_argument("--bank", required=True); ap.add_argument("--kind", default="men", choices=["men", "women", "children"])
    ap.add_argument("--style"); ap.add_argument("--seed", type=int); ap.add_argument("--project")
    ap.add_argument("--cast", help="cards of the series leads (cast.json); bank faces must not share their beard or hair")
    ap.add_argument("--as", dest="ref_as"); ap.add_argument("--changes")
    a = ap.parse_args()
    if a.cmd == "prompt":
        cmd_prompt(a)
    elif a.cmd == "ingest":
        a.sheet = a.arg; cmd_ingest(a)
    elif a.cmd == "list": cmd_list(a)
    elif a.cmd == "use":
        a.number = a.arg
        if not (a.ref_as and a.project): raise SystemExit("use needs --as and --project")
        cmd_use(a)

if __name__ == "__main__":
    main()
