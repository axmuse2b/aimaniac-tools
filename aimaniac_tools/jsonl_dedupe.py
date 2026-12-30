"""Deduplicate JSON Lines by a key field."""
import argparse, json, sys

def _lookup(rec, key):
    """Resolve a dotted key path (e.g. "user.id"); (False, None) if absent."""
    cur = rec
    for part in key.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return False, None
        cur = cur[part]
    return True, cur

def dedupe(lines, key, keep="first"):
    seen={}; order=[]; passthrough=[]; errors=0
    for i,line in enumerate(lines):
        line=line.strip()
        if not line: continue
        try: rec=json.loads(line)
        except json.JSONDecodeError as e:
            print(f"line {i+1}: invalid JSON: {e}",file=sys.stderr); errors+=1; continue
        found, value = _lookup(rec, key) if isinstance(rec, dict) else (False, None)
        if not found:
            passthrough.append((i,rec)); continue
        k=json.dumps(value,sort_keys=True)
        if k not in seen: order.append(k)
        if keep=="first" and k in seen: continue
        seen[k]=(i,rec)
    out=sorted(list(seen.values())+passthrough)
    return [r for _,r in out],errors

def main(argv=None):
    p=argparse.ArgumentParser(prog="jsonl-dedupe")
    p.add_argument("--key",required=True,help="key field, dotted path allowed e.g. user.id")
    p.add_argument("--keep",choices=["first","last"],default="first")
    p.add_argument("file",nargs="?",help="input file (default stdin)")
    a=p.parse_args(argv)
    lines=open(a.file) if a.file else sys.stdin
    records,errors=dedupe(lines,a.key,a.keep)
    for r in records: print(json.dumps(r,ensure_ascii=False))
    return 2 if errors else 0

if __name__=="__main__":
    raise SystemExit(main())
