# Check — Lock the Character, Lock the Look

Slug: `u-jackxyz72-lock-the-character-lock-the-look-5384e976`
Gate: 1–1000 characters.

## Grader-style local test (14 Dec 2026)

- Copied the entry to a temp folder, made it read-only (files `0444`, folders `0555`).
- Ran `main.py` as user `nobody` from `cwd=/` with a separate writable output dir (`MAKEFUN_OUTPUT_DIR`), twice into the same output.
- Run 1: exit 0. Run 2: exit 0.
- `entry.txt` byte-identical across both runs (`cmp` clean), sha256 `22f3818a18b0be1393a2c14282dd23eb3d053b75588574fcab6ba08b30014329`.
- Output length: 998 characters (1022 bytes UTF-8) — inside the 1–1000 character gate.
- Program writes only `entry.txt`; it does not delete the output directory.

## Static checks

- README: 3 linked make.fun badges with slug segment (competition, rank, reward); rank/reward URLs contain `/jawaddevisser-coder/makefun-micro-lock-character/`.
- LICENSE first line: `SPDX-License-Identifier: MIT`.
- `.makefun/freshness.json`: exactly 287 bytes.
