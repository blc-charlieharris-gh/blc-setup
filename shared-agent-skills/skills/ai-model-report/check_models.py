#!/usr/bin/env python3
"""What changed in OpenRouter's and Higgsfield's public model lists since the last report.

  check_models.py          compare with snapshot.json, change nothing
  check_models.py --save   compare, then keep today's lists as the new snapshot (after the report is written)

Public pages only: no keys, no paid calls.
"""
import datetime, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "snapshot.json"
OR = "https://openrouter.ai/api/v1"
HF = "https://open.higgsfield.ai"


def get(url):
    r = subprocess.run(["curl", "-sSfL", "-m", "60", "--", url], capture_output=True)
    if r.returncode:
        raise RuntimeError(f"{url}: {r.stderr.decode(errors='ignore').strip()}")
    return r.stdout.decode(errors="ignore")


def openrouter():
    out = {}
    for kind, path in (("video", "/videos/models"), ("image", "/models?output_modalities=image")):
        for m in json.loads(get(OR + path))["data"]:
            if m["id"].startswith("openrouter/") or m["id"].endswith(":batch"):
                continue
            price = m.get("pricing_skus") if kind == "video" else m.get("pricing")
            made = datetime.date.fromtimestamp(m["created"]).isoformat() if m.get("created") else None
            out[m["id"]] = {"kind": kind, "added": made, "price": price,
                            "sizes": m.get("supported_resolutions"), "takes": m.get("required_input_modalities")}
    return out


def higgsfield():
    out = {}
    for slug in re.findall(r'/models/((?:[a-z0-9.\-]+/)+[a-z0-9.\-]+)/playground', get(HF + "/explore")):
        out[slug] = {"price": None}
    page = get(HF + "/pricing").replace('\\"', '"')
    marks = list(re.finditer(r'\{id:"[^"]+",slug:"([^"]+)",model_slug:"', page))
    for i, m in enumerate(marks):
        seg = page[m.end(): marks[i + 1].start() if i + 1 < len(marks) else m.end() + 9000]
        opts = re.findall(r'amount:"([\d.]+)".{0,420}?configuration:\$R\[\d+\]=\{resolution:"([^"]+)"', seg)
        out[m[1]] = {"price": sorted({f"{res} ${usd}" for usd, res in opts}) or None}
    return out


def diff(name, old, new):
    lines = [f"NEW      {k}  {json.dumps(new[k])}" for k in sorted(new.keys() - old.keys())]
    lines += [f"GONE     {k}" for k in sorted(old.keys() - new.keys())]
    for k in sorted(new.keys() & old.keys()):
        for f in sorted(new[k]):
            if new[k][f] != old[k].get(f):
                lines.append(f"CHANGED  {k} {f}: {json.dumps(old[k].get(f))} -> {json.dumps(new[k][f])}")
    print(f"\n## {name}: {len(new)} models, {len(lines)} changes")
    print("\n".join(lines) or "nothing changed")


def main():
    now, failed = {}, False
    for name, fn, least in (("openrouter", openrouter, 40), ("higgsfield", higgsfield, 20)):
        try:
            got = fn()
            if len(got) < least:
                raise RuntimeError(f"only {len(got)} models read, the page has probably changed shape")
            now[name] = got
        except Exception as e:  # a list we couldn't read must never look like "nothing changed"
            failed = True
            print(f"\n## {name}: COULDN'T READ IT: {e}")
    old = json.loads(SNAP.read_text()) if SNAP.exists() else {}
    print(f"Last snapshot: {old.get('date', 'none yet')}")
    for name in now:
        if name in old:
            diff(name, old[name], now[name])
        else:
            print(f"\n## {name}: {len(now[name])} models, first snapshot")
    if "--save" in sys.argv:
        SNAP.write_text(json.dumps({**old, **now, "date": datetime.date.today().isoformat()}, indent=1, sort_keys=True) + "\n")
        print("\nSaved as the new snapshot.")
    sys.exit(1 if failed else 0)


main()
