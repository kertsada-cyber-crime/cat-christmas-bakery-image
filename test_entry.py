#!/usr/bin/env python3
"""Local gate checks for the Christmas bakery cat entry.

Runs main.py exactly the way the grader does (python3 -P -s main.py) and
verifies the gate: /output/entry.png is a whole PNG, 1024x1024, at most
1 MiB. Runs main.py twice and checks the output is byte-identical
(deterministic), and re-renders gen_image.py to confirm the committed
entry.png matches a fresh render.

Usage: python3 test_entry.py
"""
import hashlib
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/output/entry.png"


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run_main():
    result = subprocess.run(
        [sys.executable, "-P", "-s",
         os.path.join(HERE, "main.py")],
        capture_output=True, text=True, timeout=60)
    return result


def check_gate(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    assert head[12:16] == b"IHDR", "no IHDR chunk"
    width, height = struct.unpack(">II", head[16:24])
    assert (width, height) == (1024, 1024), "size is %dx%d" % (width, height)
    size = os.path.getsize(path)
    assert size <= 1048576, "too big: %d bytes" % size
    return width, height, size


def main():
    checks = []

    def check(name, fn):
        try:
            fn()
        except Exception as exc:  # noqa: BLE001 - report, don't crash
            checks.append((name, False, str(exc)))
        else:
            checks.append((name, True, ""))

    # 1. main.py runs cleanly under the grader's flags
    first = run_main()

    def _first_ok():
        if first.returncode != 0:
            raise AssertionError((first.stderr or first.stdout).strip())

    check("main.py runs (python3 -P -s)", _first_ok)
    check("gate: /output/entry.png valid PNG 1024x1024 <= 1 MiB",
          lambda: check_gate(OUT))
    first_hash = sha256(OUT) if os.path.exists(OUT) else ""

    # 2. second run is byte-identical (deterministic)
    second = run_main()

    def _second_ok():
        if second.returncode != 0:
            raise AssertionError((second.stderr or second.stdout).strip())

    check("main.py runs a second time", _second_ok)

    def _deterministic():
        if sha256(OUT) != first_hash:
            raise AssertionError("hash changed between runs")

    check("output is deterministic (same sha256 twice)", _deterministic)

    # 3. committed entry.png matches a fresh render of gen_image.py
    def _fresh_render_matches():
        before = sha256(os.path.join(HERE, "entry.png"))
        result = subprocess.run(
            [sys.executable, os.path.join(HERE, "gen_image.py")],
            capture_output=True, text=True, timeout=120)
        assert result.returncode == 0, result.stderr.strip()
        after = sha256(os.path.join(HERE, "entry.png"))
        assert before == after, "gen_image.py is not deterministic"
    check("gen_image.py re-renders byte-identical entry.png",
          _fresh_render_matches)

    # 4. committed entry.png itself passes the gate
    check("gate: committed entry.png valid PNG 1024x1024 <= 1 MiB",
          lambda: check_gate(os.path.join(HERE, "entry.png")))

    failed = 0
    for name, ok, detail in checks:
        print("%s %s%s" % ("PASS" if ok else "FAIL", name,
                           (" — " + detail) if detail and not ok else ""))
        failed += 0 if ok else 1
    print("%d passed, %d failed" % (len(checks) - failed, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
