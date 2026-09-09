#!/usr/bin/env python3
"""Readiness engine for Jarvis trainer — deterministic, sourced verbatim from
jarvis_program_templates_seed.json ('readiness' block). LLM narrates, this computes.

Inputs each morning: HRV (SDNN ms) today + 7-day avg, sleep hours, RHR today + 7-day avg,
optional subjective 1-5. Outputs: score, light (green/yellow/red), and the session modifier.
"""
import json, os, argparse

SEED = os.path.join(os.path.dirname(__file__), "jarvis_program_templates_seed.json")

def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))

def compute(hrv_today, hrv_7d, sleep_h, rhr_today, rhr_7d, subjective=None):
    hrv_dev = (hrv_today - hrv_7d) / hrv_7d
    hrv_s = clamp((hrv_dev + 0.15) / 0.20)
    sleep_s = clamp((sleep_h - 5.5) / 1.5)
    rhr_s = clamp(1 - (rhr_today - rhr_7d - 3) / 5)
    subj_s = (subjective - 1) / 4 if subjective is not None else 0.75
    score = 0.40*hrv_s + 0.25*sleep_s + 0.20*rhr_s + 0.15*subj_s

    light = "green" if score >= 0.70 else ("yellow" if score >= 0.45 else "red")
    # Hard overrides
    notes = []
    if sleep_h < 5.5 and light == "green":
        light = "yellow"; notes.append("sleep <5.5h -> capped at yellow")
    if subjective == 0:  # sentinel for sick/injured
        light = "red"; notes.append("self-report sick/injured -> red")

    mods = json.load(open(SEED))["readiness"]["modifiers"][light]
    return {
        "components": {"hrv_s": round(hrv_s,2), "sleep_s": round(sleep_s,2),
                        "rhr_s": round(rhr_s,2), "subj_s": round(subj_s,2)},
        "score": round(score,3), "light": light, "modifier": mods, "overrides": notes,
    }

def render(r):
    L = r["light"].upper()
    m = r["modifier"]
    out = [f"READINESS: {L}  (score {r['score']})",
           f"  components: {r['components']}"]
    if r["overrides"]:
        out.append("  overrides: " + "; ".join(r["overrides"]))
    if r["light"] == "green":
        out.append("  -> Run as written. Permission to push the top set. Conditioning up to Z5.")
    elif r["light"] == "yellow":
        out.append(f"  -> -1 set on compounds, load x{m.get('load_multiplier',0.9)}, no PRs, conditioning capped {m.get('conditioning_cap')}, no plyos.")
    else:
        out.append("  -> Swap to recovery: " + ", ".join(m["recovery_session"]))
    return "\n".join(out)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--hrv", type=float, required=True); p.add_argument("--hrv7", type=float, required=True)
    p.add_argument("--sleep", type=float, required=True)
    p.add_argument("--rhr", type=float, required=True); p.add_argument("--rhr7", type=float, required=True)
    p.add_argument("--subj", type=float, default=None, help="1-5, or 0 for sick/injured")
    a = p.parse_args()
    print(render(compute(a.hrv, a.hrv7, a.sleep, a.rhr, a.rhr7, a.subj)))
