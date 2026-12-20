#!/usr/bin/env python3
"""What changed in OpenRouter's and Higgsfield's public model lists since the last report.

  check_models.py          compare with snapshot.json, change nothing
  check_models.py --save   compare, then keep today's lists as the new snapshot (after the report is written)
  check_models.py --find "kling 3" "gpt-6"   where each model can be used: OpenRouter, the Higgsfield API, the Hub's list

Public pages only: no keys, no paid calls.
"""
import datetime, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "snapshot.json"
OR = "https://openrouter.ai/api/v1"
HF = "https://open.higgsfield.ai"
HUB = pathlib.Path.home() / "code/BLC/marketing-hub/marketing-agent"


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


def openrouter_text():
    """Writing and thinking models: the ones Artificial Analysis's main leaderboard ranks."""
    out = {}
    for m in json.loads(get(OR + "/models?output_modalities=text"))["data"]:
        if m["id"].startswith("openrouter/") or m["id"].endswith((":batch", ":free")):
            continue
        p = m.get("pricing") or {}
        out[m["id"]] = {"kind": "text", "price": {k: p.get(k) for k in ("prompt", "completion")},
                        "added": datetime.date.fromtimestamp(m["created"]).isoformat() if m.get("created") else None}
    return out


def hub_list():
    """Every model id in the Hub's own list on main, with whether it's on by default (Parameters > Media can override)."""
    subprocess.run(["git", "-C", str(HUB), "fetch", "-q"], capture_output=True)
    r = subprocess.run(["git", "-C", str(HUB), "show", "origin/main:supabase/functions/_shared/mediaRules.js"], capture_output=True, text=True)
    rows = re.findall(r"\{ key: '([^']+)'.*?label: '([^']+)'.*?\bid: '([^']+)'.*?\bon: (true|false)", r.stdout)
    if r.returncode or not rows:
        raise RuntimeError("the Hub's list couldn't be read, use compare_models instead")
    return {i: {"key": k, "label": l, "on_by_default": on == "true"} for k, l, i, on in rows}


def find(words):
    lists, failed = {}, False
    for name, fn in (("OpenRouter", lambda: {**openrouter_text(), **openrouter()}), ("Higgsfield API", higgsfield), ("Hub list", hub_list)):
        try:
            lists[name] = fn()
        except Exception as e:
            failed = True
            print(f"{name}: COULDN'T READ IT: {e}")
    norm = lambda t: " " + " ".join(re.findall(r"[a-z]+|[0-9]+", t.lower())) + " "  # whole words, so "kling" never finds "inkling"
    for w in words:
        print(f"\n## {w}")
        for name, models in lists.items():
            hits = [k for k, v in models.items() if all(norm(x) in norm(k + " " + str(v.get("label", ""))) for x in w.split())]
            if name == "Higgsfield API":
                for k in hits[:12]:
                    try:  # "contact_sales" = listed, but refused until Higgsfield opens it on our account (MAGI-2, Dec 2026)
                        own = get(f"{HF}/models/{k}/playground").split('"' + k + '"', 1)[-1]
                        models[k] = {**models[k], "open_to_us": (re.search(r'availability_state:"(\w+)"', own) or [0, "unknown"])[1]}
                    except Exception:
                        models[k] = {**models[k], "open_to_us": "couldn't read"}
            print(f"{name}: " + ("; ".join(f"{k} {json.dumps(models[k])}" for k in hits[:12]) or "not listed"))
            if len(hits) > 12:
                print(f"  and {len(hits) - 12} more, use a fuller name")
    sys.exit(1 if failed else 0)


def higgsfield():
    out = {}
    for slug in re.findall(r'/models/((?:[a-z0-9.\-]+/)+[a-z0-9.\-]+)/playground', get(HF + "/explore")):
        out[slug] = {"price": None}
    for slug in re.findall(r'/models/((?:[a-z0-9.\-]+/)+[a-z0-9.\-]+)/playground', get(HF + "/sitemap.xml")):
        out.setdefault(slug, {"price": None})  # older models, such as PixVerse V6, are only in the sitemap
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
    for name, fn, least in (("openrouter", openrouter, 40), ("openrouter_text", openrouter_text, 200), ("higgsfield", higgsfield, 20)):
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


if "--find" in sys.argv:
    find(sys.argv[sys.argv.index("--find") + 1:])
main()
