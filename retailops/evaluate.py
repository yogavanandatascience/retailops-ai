"""Repeatable, small golden-set regression checks; not a production quality estimate."""
import argparse
import json
from statistics import median
from .config import DATA, REPORTS
from .db import initialize
from .security import authenticate
from .agent import answer

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--mode",choices=["demo","ollama"],default="demo")
    args=parser.parse_args()
    initialize()
    cases=json.loads((DATA/"golden_cases.json").read_text())
    results=[]
    for case in cases:
        actual=answer(case["question"],authenticate(case["token"]),args.mode,log=False)
        text=actual["answer"].lower()
        sources={s["id"] for s in actual["sources"]}
        criteria={"status":actual["status"]==case["expect_status"],
                  "required_text":all(x.lower() in text for x in case["contains"]),
                  "no_forbidden_text":all(x.lower() not in text for x in case["excludes"]),
                  "required_sources":set(case["sources"])<=sources,
                  "no_evidence_for_non_answer":bool(case["sources"]) or not sources}
        passed=all(criteria.values())
        results.append({"id":case["id"],"pass":passed,"checks":criteria,"status":actual["status"],
                        "latency_ms":actual["latency_ms"],"planner":actual["planner"],"retrieval":actual["retrieval"]})
        print(f'{case["id"]}: {"PASS" if passed else "FAIL"} ({actual["status"]})')
    n=sum(r["pass"] for r in results)
    report={"mode":args.mode,"passed":n,"total":len(results),"pass_rate":n/len(results),
            "median_latency_ms":median(r["latency_ms"] for r in results),"results":results,
            "limitation":"Synthetic regression benchmark, not independently validated production accuracy."}
    REPORTS.mkdir(exist_ok=True)
    output=REPORTS/f"evaluation_{args.mode}.json"
    output.write_text(json.dumps(report,indent=2)+"\n")
    print(f"Passed {n}/{len(results)} | report: {output}")
    return 0 if n==len(results) else 1

if __name__=="__main__":
    raise SystemExit(main())
