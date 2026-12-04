#!/usr/bin/env python3
"""Casting cards: make characters that cannot be mistaken for each other.

Every character is a card: one value per slot (build, hair, facial hair, hat, clothes tone ...).
Two cards are compared with a DIFFERENCE SCORE = sum of slot weights where they differ
(ordinal slots like build or age give half credit for neighbouring values).
A new character must beat RULES.min_score against everyone in the scene AND differ in at least
RULES.min_far_slots slots you can see from across the room (build, height, hair, facial hair, hat, clothes tone...).

usage:
  cast.py add     --file cast.json --name "THE DEADPAN ONE" --set build=heavyset facial_hair="thick bushy" ...
  cast.py new     --file cast.json --name "THE BOSS" [--scene "A,B"] [--set slot=value ...] [--seed 7] [--style "..."]
  cast.py check   --file cast.json [--scene "A,B,C"]          # score table for everyone (or a scene)
  cast.py prompt  --file cast.json --name "THE BOSS" [--style "..."]
  cast.py batch   --count 1000 [--out cards.json] [--seed 1]    # N cards, every pair passes the rules
Values in --set may be any unique part of an option ("bushy" -> "thick bushy mustache").
"""
import argparse, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(open(os.path.join(HERE, "slots.json")))
SLOTS, RULES, VOICE = SPEC["slots"], SPEC["rules"], SPEC["voice"]
ORIGINS, AGE_HAIR = SPEC.get("origins", {}), SPEC.get("age_hair", {})

def resolve(slot, text):
    opts = SLOTS[slot]["options"] if slot in SLOTS else VOICE[slot]
    t = text.lower().strip()
    exact = [o for o in opts if o.lower() == t]
    if exact: return exact[0]
    hits = [o for o in opts if t in o.lower()]
    if len(hits) == 1: return hits[0]
    raise SystemExit(f"'{text}' for {slot}: " + ("matches several: " + ", ".join(hits) if hits else "no match. Options: " + ", ".join(opts)))

def slot_diff(slot, a, b):
    s = SLOTS[slot]
    if a == b: return 0.0
    if s["ordinal"]:
        i, j = s["options"].index(a), s["options"].index(b)
        return min(1.0, abs(i - j) / 2)
    return 1.0

def score(c1, c2):
    total, far = 0.0, []
    for slot, s in SLOTS.items():
        if slot == "facial_hair" and "woman" in (c1.get("sex"), c2.get("sex")):
            continue
        d = slot_diff(slot, c1["look"][slot], c2["look"][slot])
        total += s["weight"] * d
        if s["far"] and d >= 1.0:
            far.append(slot)
    return round(total, 1), far

def shared_signature(c1, c2):
    return [s for s in RULES.get("must_differ", []) if c1["look"][s] == c2["look"][s]
            and not (s == "facial_hair" and "woman" in (c1.get("sex"), c2.get("sex")))]

def passes(c1, c2, scene=True):
    """scene=True: the two share a scene, so signature slots must also differ.
    scene=False: library rule (score and far slots only)."""
    sc, far = score(c1, c2)
    shared = shared_signature(c1, c2) if scene else []
    return sc >= RULES["min_score"] and len(far) >= RULES["min_far_slots"] and not shared, sc, far

def random_card(rng, fixed=None, sex="man"):
    fixed = fixed or {}
    look = {slot: rng.choice(s["options"]) for slot, s in SLOTS.items()}
    voice = {k: rng.choice(v) for k, v in VOICE.items()}
    for k, v in fixed.items():
        (look if k in SLOTS else voice)[k] = v
    # keep the person believable: origin decides skin range and accent; old age decides hair colour
    o = ORIGINS.get(look["origin"])
    if o:
        if "skin" not in fixed and look["skin"] not in o["skin"]: look["skin"] = rng.choice(o["skin"])
        if "accent" not in fixed and voice["accent"] not in o["accent"]: voice["accent"] = rng.choice(o["accent"])
    if "hair_colour" not in fixed and look["age"] in AGE_HAIR and look["hair_colour"] not in AGE_HAIR[look["age"]]:
        look["hair_colour"] = rng.choice(AGE_HAIR[look["age"]])
    if sex == "woman": look["facial_hair"] = "clean-shaven"
    if look["head_hair"] in ("completely bald",): look["hair_colour"] = "none"
    return {"sex": sex, "look": look, "voice": voice}

def describe(card, style=None):
    L, he = card["look"], ("she" if card.get("sex") == "woman" else "he")
    person = "woman" if card.get("sex") == "woman" else "man"
    hair = L["head_hair"] if L["hair_colour"] in ("none", None) else f"{L['hair_colour']} {L['head_hair']}"
    bits = [f"a {L['origin']} {person} {L['age']}", L["build"], L["height"], L["skin"], L["face_shape"], L["nose"], hair]
    if card.get("sex") != "woman": bits.append(L["facial_hair"])
    if L["eyes"] != "no glasses": bits.append(L["eyes"])
    if L["mark"] != "no special mark": bits.append(L["mark"])
    wear = f"{L['headwear']}, a {L['clothes_tone']} {L['clothes']}"
    sheet = ("Character reference sheet of ONE person only, plain light grey studio background. "
             f"Two views of the same {person} side by side: a full-body front view standing straight, and a large face close-up looking into the camera. "
             + (f"{style}. " if style else "")
             + f"{he.capitalize()} is " + ", ".join(bits) + f". {he.capitalize()} wears {wear}. "
             "Nobody else in the picture. No text, no labels.")
    short = ", ".join([L["build"], hair] + ([L["facial_hair"]] if card.get("sex") != "woman" else [])
                      + ([L["eyes"]] if L["eyes"] != "no glasses" else []) + [L["headwear"], f"{L['clothes_tone']} {L['clothes']}"]
                      + ([L["mark"]] if L["mark"] != "no special mark" else []))
    V = card["voice"]
    voice = f"{V['pitch']}, {V['pace']}, {V['texture']} voice with a {V['accent']} accent"
    return sheet, short, voice

def load(path):
    return json.load(open(path)) if path and os.path.exists(path) else {"characters": {}}

def save(path, lib):
    json.dump(lib, open(path, "w"), indent=1, ensure_ascii=False)

def parse_set(pairs):
    out = {}
    for p in pairs or []:
        k, v = p.split("=", 1)
        k = k.strip()
        if k not in SLOTS and k not in VOICE: raise SystemExit(f"unknown slot '{k}'. Slots: {', '.join(list(SLOTS) + list(VOICE))}")
        out[k] = resolve(k, v)
    return out

def scene_members(lib, scene):
    names = [n.strip() for n in scene.split(",")] if scene else list(lib["characters"])
    missing = [n for n in names if n not in lib["characters"]]
    if missing: raise SystemExit("not in the cast file: " + ", ".join(missing))
    return {n: lib["characters"][n] for n in names}

def table(members):
    names = list(members)
    print("DIFFERENCE SCORES (need >= %s and >= %s far slots)" % (RULES["min_score"], RULES["min_far_slots"]))
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            ok, sc, far = passes(members[a], members[b])
            sh = shared_signature(members[a], members[b])
            why = [] if ok else ([f"only {len(far)} far slots differ"] if len(far) < RULES["min_far_slots"] else []) + \
                  ([f"score below {RULES['min_score']}"] if sc < RULES["min_score"] else []) + ([f"same {', '.join(sh)}"] if sh else [])
            print(f"  {'PASS' if ok else 'FAIL'}  {sc:5}  far={len(far)}  {a}  vs  {b}" + ("" if ok else "   <- " + "; ".join(why)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["add", "new", "check", "prompt", "batch"])
    ap.add_argument("--file"); ap.add_argument("--name"); ap.add_argument("--scene")
    ap.add_argument("--set", nargs="*"); ap.add_argument("--seed", type=int)
    ap.add_argument("--style"); ap.add_argument("--sex", default="man")
    ap.add_argument("--count", type=int, default=1000); ap.add_argument("--out")
    a = ap.parse_args()
    rng = random.Random(a.seed)

    if a.cmd == "batch":
        cards, tries = [], 0
        while len(cards) < a.count and tries < a.count * 200:
            tries += 1
            c = random_card(rng, sex=a.sex)
            if all(passes(c, o, scene=False)[0] for o in cards): cards.append(c)
        scores = [score(cards[i], cards[j])[0] for i in range(len(cards)) for j in range(i + 1, len(cards))]
        print(f"made {len(cards)} cards in {tries} tries; every pair passes. Typical difference score {sum(scores)/max(1,len(scores)):.1f}, lowest {min(scores) if scores else '-'}")
        if a.out: json.dump(cards, open(a.out, "w"), indent=1)
        return

    lib = load(a.file)
    if a.cmd == "add":
        fixed = parse_set(a.set)
        missing = [s for s in SLOTS if s not in fixed]
        card = random_card(rng, fixed, a.sex)
        card["unset"] = missing  # filled at random; say so
        lib["characters"][a.name] = card; save(a.file, lib)
        print(f"added {a.name}" + (f" (slots not given, filled at random: {', '.join(missing)})" if missing else ""))
    elif a.cmd == "new":
        others = scene_members(lib, a.scene) if (a.scene or lib["characters"]) else {}
        others.pop(a.name, None)
        everyone = {k: v for k, v in lib["characters"].items() if k != a.name}
        fixed = parse_set(a.set)
        for t in range(20000):
            c = random_card(rng, fixed, a.sex)
            if all(passes(c, o)[0] for o in others.values()) and all(passes(c, o, scene=False)[0] for o in everyone.values()): break
        else:
            raise SystemExit("could not find a card that passes against this scene with those fixed slots; loosen --set")
        lib["characters"][a.name] = c; save(a.file, lib)
        print(f"NEW CHARACTER: {a.name}  (found on try {t+1})")
        for k, v in c["look"].items(): print(f"  {k:13} {v}")
        print("  voice        " + describe(c)[2])
        if others: table({**others, a.name: c})
        sheet, short, voice = describe(c, a.style)
        print("\nPICTURE PROMPT:\n" + sheet + "\n\nVIDEO PROMPT LINE:\n" + short + "\n\nVOICE:\n" + voice)
    elif a.cmd == "check":
        table(scene_members(lib, a.scene))
    elif a.cmd == "prompt":
        sheet, short, voice = describe(lib["characters"][a.name], a.style)
        print("PICTURE PROMPT:\n" + sheet + "\n\nVIDEO PROMPT LINE:\n" + short + "\n\nVOICE:\n" + voice)

if __name__ == "__main__":
    main()
