import json
from collections import defaultdict, Counter

path = "/mnt/user-data/outputs/story-blueprint-engine/references/blueprints.json"
out = "/mnt/user-data/outputs/story-blueprint-engine/references/INDEX.md"
d = json.load(open(path))

# ---- order emotional cores by frequency, then alpha ----
core_counts = Counter(b["emotional_core"] for b in d)
cores_ordered = sorted(core_counts, key=lambda c: (-core_counts[c], c))

lines = []
lines.append("# Story Blueprint Library — INDEX")
lines.append("")
lines.append(f"**{len(d)} blueprints.** Auto-generated from `blueprints.json` — do not edit by hand; rebuild with `build_index.py` after any library change.")
lines.append("")
lines.append("This is a browse-list for finding a blueprint fast. Grouped by emotional core (the usual way in: *\"I need a grief story\"*). Each line: **ID · Title** — the visual promise (the one image the film delivers) · *[engine → ending]*. Pull the full record from `blueprints.json` by ID.")
lines.append("")

# ---- quick legend of what's inside ----
lines.append("## What's on the shelf")
lines.append("")
lines.append("| Emotional core | Count |")
lines.append("|---|---|")
for c in cores_ordered:
    lines.append(f"| {c} | {core_counts[c]} |")
lines.append("")

# ---- main grouped listing ----
lines.append("---")
lines.append("")
by_core = defaultdict(list)
for b in d:
    by_core[b["emotional_core"]].append(b)

for c in cores_ordered:
    entries = sorted(by_core[c], key=lambda b: b["id"])
    lines.append(f"## {c.upper()}  ({len(entries)})")
    lines.append("")
    for b in entries:
        root = b["provenance"]["source"].split(";")[0].split("(")[0].strip()
        lines.append(f"- **{b['id']} · {b['title']}** — {b['visual_promise']}  ")
        lines.append(f"  *{b['action_engine']} → {b['ending']} · twist: {b['twist']} · {b['runtime_range']} · root: {root}*")
    lines.append("")

# ---- secondary lookup: by action engine ----
lines.append("---")
lines.append("")
lines.append("## Cross-index: by action engine")
lines.append("")
lines.append("*Same blueprints, sorted by the kind of action that carries them — for when you know the FORM you want before the feeling.*")
lines.append("")
by_engine = defaultdict(list)
for b in d:
    by_engine[b["action_engine"]].append(b)
for eng in sorted(by_engine):
    ids = ", ".join(f"{b['id']} ({b['title']})" for b in sorted(by_engine[eng], key=lambda b: b["id"]))
    lines.append(f"- **{eng}** — {ids}")
lines.append("")

# ---- tertiary lookup: house-style candidates ----
hs = [b for b in d if "house-style-candidate" in b.get("tags", [])]
if hs:
    lines.append("---")
    lines.append("")
    lines.append("## House-style candidates")
    lines.append("")
    lines.append("*Weighty content (sacrifice / power / war / awe / big grief) where the painterly 3D-CG house style is the soft default.*")
    lines.append("")
    for b in sorted(hs, key=lambda b: b["id"]):
        lines.append(f"- **{b['id']} · {b['title']}** — {b['emotional_core']}")
    lines.append("")

open(out, "w").write("\n".join(lines))
print(f"Wrote INDEX.md — {len(d)} blueprints, {len(cores_ordered)} emotional groups, {len(by_engine)} engine groups")
print(f"House-style candidates flagged: {len(hs)}")
