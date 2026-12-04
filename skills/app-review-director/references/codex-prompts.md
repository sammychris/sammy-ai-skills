# Writing prompts for Codex

Codex is the builder. Your prompts must be complete enough that Codex can act without asking, and checkable enough that the next review can confirm the fix.

## Rules
1. **One task per prompt,** titled "Task X — <what>". Bugs (screens failing to load, data wrong) get their own task, separate from design fixes.
2. **Say what should be true, positively.** "Status chips: Expired uses grey with a clock icon" beats "don't make expired green". Short, concrete, measurable (sizes in dp, exact labels, exact colours from DESIGN.md token names).
3. **Name the standard.** Start with "per DESIGN.md" and, where DESIGN.md is silent, "per Material Design 3".
4. **Keep scope tight.** List the screens and components to change. State what stays untouched: "Change layout and styling only; leave data, navigation and routes as they are."
5. **Protect data.** Anything touching the database says: "Back up first. List every record you plan to change and wait for approval. No reseeding or deleting."
6. **Bugs: explain first, then fix.** "Find the exact cause and explain it in plain words before changing anything."
7. **Ask for proof.** End every prompt with the screenshots Codex must send back, following the DESIGN.md screenshot checklist (named screens and states).
8. **Model choice:** Suggest Sol for multi-screen or bug-hunting tasks and Luna for small single-component fixes, in one line above the block.
9. **Order:** Give the prompts in the order Sammy should send them: bugs and Blockers first, then shared components (like PostCard), then per-screen layout, then polish.

## Template
```
Task <letter> — <short name>
<one-sentence goal>
<numbered or dashed list of what should be true afterwards, positively phrased, with exact values>
Scope: <screens/components>. Leave <what stays untouched>.
Send screenshots of: <list>.
```
