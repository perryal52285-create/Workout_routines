# Workout_routines

A structured workout knowledge base built for **Jarvis** (Alex's Home Assistant-based personal assistant). Everything is machine-readable JSON so Jarvis can fetch a file, parse by field, and use it to program sessions, answer questions, or build warm-ups and finishers on the fly.

## How Jarvis should use this

1. Fetch `manifest.json` first. It indexes every file, documents the entry schema, and lists suggested query routes.
2. Fetch the relevant data file and filter by `focus`, `equipment`, `id`, or group.
3. Raw files are available at `https://raw.githubusercontent.com/perryal52285-create/Workout_routines/main/<filename>`.

## Contents

| File | What's inside | Entries |
|------|---------------|---------|
| `athlete_profile.json` | Alex's training history, programs (Mind Pump MAPS Anabolic + MAPS Cardio, PPL hybrid, Landmine), representative lifts, conditioning baseline, 2026 goals | profile |
| `boxing_muaythai.json` | Boxing/Muay Thai mobility + round-based cardio/conditioning drills | 28 |
| `vo2max.json` | VO2 max protocols with HR zones and weekly guidance | 13 |
| `accessory_prehab.json` | Accessory/prehab by region: rotator cuff/shoulder, hip flexor, lower back, ankle, wrist/grip, core | 69 |

**Total: 110 drills/protocols, all at an advanced training level.**

## Entry schema

Every drill/exercise object shares a common shape:

```json
{
  "id": "vo2_001",
  "name": "Norwegian 4x4",
  "focus": ["maximize time at VO2max"],
  "equipment": ["run", "bike", "row"],
  "prescription": { "work": "4 x 4 min at 90-95% HRmax", "recovery": "3 min" },
  "execution": "...",
  "coaching_cues": ["..."],
  "progression": "...",
  "regression": "...",
  "common_faults": ["..."],
  "carryover": "...",
  "caution": "..."
}
```

`id` prefixes: `bmt_mob_` (boxing mobility), `bmt_con_` (boxing conditioning), `vo2_` (VO2 max), `acc_rc_` (rotator cuff), `acc_hf_` (hip flexor), `acc_lb_` (lower back), `acc_ank_` (ankle), `acc_wg_` (wrist/grip), `acc_core_` (core).

## Programming guidance

Built around Alex's existing base (experienced lifter on MAPS programs, comfortable with sled work, carries, and row/bike sprint intervals). Keep hard VO2 work to about two sessions per week given concurrent lifting, separate it from heavy leg days by 24-48h, weave mobility and accessory work into warm-ups and finishers, and progress one variable at a time.

## Sources

Athlete data consolidated from Alex's Google Drive (workout logs, routines, MAPS Cardio and Landmine program PDFs). Protocol parameters verified against published references: the Norwegian 4x4 (NTNU), Billat 30/30, Tabata et al. (1996), Gibala SIT, and Buchheit's 30-15 Intermittent Fitness Test.

*Not medical advice. Advanced protocols carry injury risk; warm up thoroughly and stop if you feel pain.*
