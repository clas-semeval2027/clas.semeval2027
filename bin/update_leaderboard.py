#!/usr/bin/env python3
"""Build _data/leaderboard.json from the scores.json files written by evaluate.py.

Expected layout of the results folder (one scores.json per scored run):

    results/
      preliminary/                       <- phase: preliminary | final
        <team>/
          meta.json                      <- optional: {"method": "...", "reference": false}
          <submission>/                  <- e.g. 1, 2 (any name)
            <model>/                     <- Llama-3.1-8B-Instruct | tiny-aya-global
              <track>/scores.json        <- t1 | t2 | t3-ja | t3-ru | t3-de | bonus

The prompting baseline can be added as a team folder (e.g. "baseline") with
{"method": "Prompting baseline", "reference": true} in its meta.json. Reference
rows are shown in grey and are not ranked.

For each team and ranking, the best submission of the phase is kept.

Usage
-----
python bin/update_leaderboard.py --results /path/to/results --phase preliminary
python bin/update_leaderboard.py --clear          # reset to an empty leaderboard
"""

import argparse
import datetime as dt
import json
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
OUT = SITE / "_data" / "leaderboard.json"

MODELS = {"Llama-3.1-8B-Instruct", "tiny-aya-global"}
TRACKS = {"t1": None, "t2": None, "t3-ja": "ja", "t3-ru": "ru", "t3-de": "de", "bonus": None}


def load_entries(results: Path, phase: str) -> list:
    best = {}
    phase_dir = results / phase
    if not phase_dir.is_dir():
        raise SystemExit(f"no folder {phase_dir}")

    for team_dir in sorted(p for p in phase_dir.iterdir() if p.is_dir()):
        meta_path = team_dir / "meta.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        for scores in sorted(team_dir.glob("*/*/*/scores.json")):
            track_dir, model = scores.parent.name, scores.parent.parent.name
            if model not in MODELS:
                print(f"skip (unknown model '{model}'): {scores}")
                continue
            if track_dir not in TRACKS:
                print(f"skip (unknown track '{track_dir}'): {scores}")
                continue

            overall = json.loads(scores.read_text(encoding="utf-8"))["overall"]
            track = "t3" if track_dir.startswith("t3") else track_dir
            entry = {
                "team": meta.get("team", team_dir.name),
                "method": meta.get("method", ""),
                "reference": bool(meta.get("reference", False)),
                "track": track,
                "target": TRACKS[track_dir],
                "model": model,
                "submission": scores.parent.parent.parent.name,
                "n_pairs": overall.get("n_pairs"),
            }
            if track == "bonus":
                entry.update(score=overall["rss"], lfs=overall["lfs"], rr=overall["rr"])
            else:
                entry.update(score=overall["lss"], lfs=overall["lfs"], **{"or": overall["or"]}, lq=overall["lq"])

            entry["fmt"] = {k: f"{entry[k]:.3f}" for k in ("score", "lfs", "or", "lq", "rr") if k in entry}

            key = (entry["team"], track_dir, model)
            if key not in best or entry["score"] > best[key]["score"]:
                best[key] = entry

    return sorted(best.values(), key=lambda e: (e["track"], e["target"] or "", e["model"], -e["score"]))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--results", type=Path, help="results folder (see layout above)")
    p.add_argument("--phase", choices=["preliminary", "final"], default="preliminary")
    p.add_argument("--clear", action="store_true", help="write an empty leaderboard")
    p.add_argument("--out", type=Path, default=OUT)
    args = p.parse_args()

    if args.clear:
        entries = []
    elif args.results:
        entries = load_entries(args.results, args.phase)
    else:
        p.error("give --results or --clear")

    data = {
        "phase": args.phase,
        "updated": dt.date.today().strftime("%B %-d, %Y"),
        "entries": entries,
    }
    args.out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    n_teams = len({e["team"] for e in entries if not e["reference"]})
    print(f"{len(entries)} rows ({n_teams} teams, phase: {args.phase}) -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
