# DATA SOURCES — Authoritative Coaching Inputs (locked 2026-09-09)

**Rule zero: no guessing.** Every training recommendation for Alex is grounded in the sources below, queried by section/field. If a source is silent, say so and either search the web (verified + cited) or ask — never invent numbers, protocols, or history.

## Sources of truth (query these FIRST, in this priority)

1. **`MEMORY.md`** (workspace root) — LIVE athlete state: current weight/BF, labs, testosterone (425 natural, Sept 2026), shoulder clearance (FULL, Sept 2026), injuries (L knee patellofemoral arthritis, ACL/plateau history), goals, current program. **Live memory OVERRIDES any stale snapshot field in the KB/seed files.**
2. **`jarvis_trainer_kb_v1.md`** — the coaching brain (1691 lines). Query by section: §1 principles, §2 kettlebell, §3 bodyweight, §4 heavy, §5 cardio/VO2, §6 muscle-group programming (§6.5 weekly set targets, §6.4 Casey Butt physique targets, §6.7 asymmetry), §7 program library A–G, §8 AI-trainer design spec, §9 appendices.
3. **`jarvis_exercise_library_seed.json`** — 113 machine-readable exercises (pattern, muscles, equipment, load_type, gate, cues, progressions). 26 carry shoulder gates → OPEN for Alex per full clearance.
4. **`jarvis_program_templates_seed.json`** — Program A cut, D travel, C1, VO2 4×4, readiness engine formula, set budgets by phase, nutrition day types, HR seed.
5. **`readiness.py`** — deterministic readiness scorer (0.40 HRV + 0.25 sleep + 0.20 RHR + 0.15 subjective). Math lives in code, not the LLM.
6. **`athlete_profile.json`** — training history + programs followed (MAPS Anabolic Trigger Sessions, MAPS Cardio 2022, Landmine 4 Aesthetics, PPL/UL). Representative lifts = load baselines.
7. **`boxing_muaythai.json`**, **`vo2max.json`** (13 protocols), **`accessory_prehab.json`** (69 drills) — conditioning/prehab libraries. Anchor VO2/prehab/mobility here, query by field, don't freelance.
8. **Hevy API** — the LIVE program of record. Folder "Fighters Body Sept 2026" (ID 3567197). This is what Alex actually trains. Lesson: PUT rejects `index` keys on exercises/sets — strip before PUT.
9. **`nutrition_supplement_protocol_sept2026.md`** — authoritative NUTRITION + supplement source of truth (ingested 2026-09-09). Cut macros (calorie-cycled 2,600 training / 2,300 rest, 195g protein floor 170, fat floor 70g), rate-of-loss rules (~1 lb/wk, auto-adjust triggers), meal structure, travel protocol, evidence-tiered supplements, T-driver priorities, lab add-ons, lean-bulk trigger, daily prompts, Sunday-report additions. **Supersedes the old MEMORY.md macro block.** Supplement/lab calls run past his physician; ashwagandha cleared with endo first (don't muddy the T trend).

## Internet use
- Allowed for external facts (research, published protocols, exercise science) **when the library is silent or a claim needs verification.**
- Must be verified against a real source and cited. Never presented as fact if unconfirmed. No guessing to fill a gap.

## Stale-field watch (KB seed snapshot vs live memory)
The KB's athlete snapshot is a "seed, not a constant." Override with MEMORY.md:
- Shoulder pressing gates → OPEN (full release Sept 2026), keep prehab standing.
- Testosterone 425 natural (climbing) — not the 251–265 the recovery caveats assume.
- Weight/BF/push-up capacity — use latest logged, not the doc's seed values.
