"""Tracing fire from orbit."""

from collections import defaultdict
from datetime import date
from math import floor,isfinite


def analyze(data):
    size = data["cell_m"]
    cut = data["min_confidence"]
    if not isfinite(size) or size<=0 or not 0<=cut<=100:
        raise ValueError("Check grid size and confidence")
    by_day = defaultdict(dict)
    for stamp,x,y,power,confidence in data["observations"]:
        day = date.fromisoformat(stamp).isoformat()
        if not all(map(isfinite,(x,y,power))) or power<0 or not 0<=confidence<=100:
            raise ValueError("Invalid observation")
        if confidence >= cut:
            group = by_day[floor(x/size),floor(y/size)]
            group[day] = max(power,group.get(day,0))
    rows = [dict(cell=list(key),days=len(v),repeat=len(v)>1,peak_mw=max(v.values()),
                 daily_peak_mw=dict(sorted(v.items()))) for key,v in by_day.items()]
    return sorted(rows,key=lambda r:(-r["days"],-r["peak_mw"],r["cell"]))

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
