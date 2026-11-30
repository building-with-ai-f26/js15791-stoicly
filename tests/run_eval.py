"""Run the 10 Build 4 eval cases against a Stoicly server and save the replies.

Usage:
  python tests/run_eval.py https://js15791-stoicly.onrender.com before
  python tests/run_eval.py http://127.0.0.1:5001 iterate

Each case is one real AI call (~$0.0002). Calls are spaced 13 s apart to stay
under the 5-per-minute visitor limit. Results go to tests/results/<label>.json.
Scoring is done by a human against the rubric in tests/scorecard.md.
"""

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent


def reflect(base_url, text):
    req = urllib.request.Request(
        base_url.rstrip("/") + "/api/reflect",
        data=json.dumps({"challenge": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            body, status = json.load(resp), resp.status
    except urllib.error.HTTPError as err:
        body, status = json.load(err), err.code
    return status, body, round(time.time() - start, 1)


def main():
    base_url, label = sys.argv[1], sys.argv[2]
    cases = json.loads((HERE / "eval_cases.json").read_text())
    results = []
    for i, case in enumerate(cases):
        if i:
            time.sleep(13)
        status, body, secs = reflect(base_url, case["input"])
        print(f"{case['id']}: HTTP {status} in {secs}s")
        results.append({**case, "status": status, "seconds": secs, "reply": body})
    out = HERE / "results" / f"{label}.json"
    out.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
