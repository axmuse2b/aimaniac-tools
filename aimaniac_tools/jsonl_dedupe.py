"""Deduplicate JSON Lines by a key field."""
import argparse, json, sys

def dedupe(lines, key, keep="first"):
    seen={}; order=[]; passthrough=[]; errors=0
    for i,line in enumerate(lines):
        line=line.strip()
        if not line: continue
        try: rec=json.loads(line)
        except json.JSONDecodeError as e:
            print(f"line {i+1}: invalid JSON: {e}",file=sys.stderr); errors+=1; continue
        if not isinstance(rec,dict) or key not in rec:
            passthrough.append((i,rec)); continue
        k=json.dumps(rec[key],sort_keys=True)
        if k not in seen: order.append(k)
        if keep=="first" and k in seen: continue
        seen[k]=(i,rec)
    out=sorted(list(seen.values())+passthrough)
    return [r for _,r in out],errors

def main(argv=None):
    p=argparse.ArgumentParser(prog="jsonl-dedupe")
    p.add_argument("--key",required=True)
    p.add_argument("--keep",choices=["first","last"],default="first")
    p.add_argument("file",nargs="?",help="input file (default stdin)")
    a=p.parse_args(argv)
    lines=open(a.file) if a.file else sys.stdin
    records,errors=dedupe(lines,a.key,a.keep)
    for r in records: print(json.dumps(r,ensure_ascii=False))
    return 2 if errors else 0

if __name__=="__main__":
    raise SystemExit(main())
