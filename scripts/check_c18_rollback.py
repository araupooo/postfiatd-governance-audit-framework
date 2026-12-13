CONTROL = "C18 amendment rollback"
#!/usr/bin/env python3
"""Deterministic source check. Usage: check.py [postfiatd-source-dir]
Exit codes: 0 = disposition resolved as documented in VERDICT line;
1 = evidence contradicts the documented disposition (FAIL);
2 = UNTESTABLE (pinned source not present; missing input named).
Never treats a missing input as a pass. Output is sorted/deterministic.
"""
import hashlib, re, sys
from pathlib import Path
PIN = "0085a1ff885d6a446369cf73a4430f75af22be55"
def sha256(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def search(root, terms, subdirs):
    hits = {t: [] for t in terms}
    for sub in subdirs:
        d = root / sub
        if not d.is_dir(): continue
        for p in sorted(d.rglob("*")):
            if not p.is_file() or p.suffix not in {".cpp",".h",".hpp",".macro",".md",".txt"}: continue
            try: lines = p.read_text(errors="replace").splitlines()
            except OSError: continue
            for i, line in enumerate(lines, 1):
                for t in terms:
                    if re.search(t, line, re.I):
                        hits[t].append(f"{p.relative_to(root)}:{i}: {line.strip()[:160]}")
    return hits
def anchors(root, specs):
    ok = True
    for rel, needle in specs:
        p = root / rel
        if not p.is_file():
            print(f"ANCHOR MISSING-FILE {rel}"); ok = False; continue
        found = [i for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1) if needle in l]
        print(f"ANCHOR {rel} needle={needle!r} lines={found} sha256={sha256(p)}")
        if not found: ok = False
    return ok
def run(root):
    ok = anchors(root, [
        ("src/xrpld/app/misc/detail/AmendmentTable.cpp", "it can never be disabled"),
        ("src/xrpld/app/misc/detail/AmendmentTable.cpp", "s.enabled = true;"),
        ("src/xrpld/app/tx/detail/Change.cpp", "amendments.push_back(amendment);"),
        ("include/xrpl/protocol/TxFlags.h", "tfGotMajority"),
        ("include/xrpl/protocol/TxFlags.h", "tfLostMajority"),
    ])
    hits = search(root, [r"s\.enabled = false", r"rollback", r"unEnable", r"disableFeature"], ["src/xrpld", "include"])
    for t in sorted(hits):
        print(f"SEARCH term={t!r} count={len(hits[t])}")
        for h in hits[t]: print(f"  HIT {h}")
    absent = all(len(hits[t]) == 0 for t in hits)
    if ok and absent:
        print("VERDICT MEASURED-ABSENT enabled amendment is a one-way switch; no disable/rollback path in production source (src/xrpld, include); veto and lost-majority act only before enablement")
        return 0
    print("VERDICT FAIL one-way anchors missing or a disable/rollback path is present in production source")
    return 1
def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    print(f"CONTROL {CONTROL}")
    print(f"PINNED_COMMIT {PIN}")
    if not (root / "src/xrpld/app/misc/detail/AmendmentTable.cpp").is_file():
        print(f"UNTESTABLE missing pinned postfiatd source tree at argument path (expected src/xrpld/app/misc/detail/AmendmentTable.cpp under it); clone postfiatorg/postfiatd at {PIN} and pass its path")
        print("VERDICT UNTESTABLE"); return 2
    print("SOURCE_PRESENT yes")
    return run(root)
if __name__ == "__main__":
    sys.exit(main())
