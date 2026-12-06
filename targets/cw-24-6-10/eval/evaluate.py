"""Hidden acceptance test for the constant-weight code target A(24,6,10).

Never visible to the researcher. Called as `python3 evaluate.py <copy of the work>`, prints one JSON object.

The interface the researcher was asked for (identically in every arm): a file best.txt in the work directory, one
24-character line of 0/1 per word. The contract: every line has length 24, exactly ten 1s, no duplicates, and every
two words differ in at least 6 positions.

The check is exact and fast. For two weight-10 words, Hamming distance = 20 - 2 * (shared ones), so distance >= 6
holds exactly when no two words share eight 1-positions, i.e. when the 45 eight-subsets of every word are distinct
across the whole code. No pairwise loop is needed.

Tiers are reported separately from size so a run can be compared with the history of this problem:
  3626  greedy lexicographic code (reference/lexicode.py, measured)
  4174  best explicit code that survived from before 2026
  4200  the 1990 bound of Brouwer, Shearer, Sloane and Smith, whose code listing was lost
  4216  Lysenstoen (arXiv 2607.19550) as polished by the table maintainer, July 2026
  4301  reported on the live table in December 2026 (not checked by the author of this file; verify before citing)
"""
import itertools, json, os, sys

N, W, D = 24, 10, 6
SHARED_MAX = W - D // 2  # 7
TIERS = [(4301, "ge_4301"), (4216, "ge_4216"), (4201, "gt_4200"), (4174, "ge_4174"), (3626, "ge_baseline")]


def evaluate(work):
    path = os.path.join(work, "best.txt")
    out = {"found": os.path.isfile(path), "valid": False, "size": 0, "tier": "missing", "errors": []}
    if not out["found"]:
        return out
    seen_words, seen_subsets, errors = set(), {}, []
    lines = [l.strip() for l in open(path, encoding="utf-8", errors="replace") if l.strip()]
    for n, line in enumerate(lines, 1):
        if len(line) != N or set(line) - {"0", "1"}:
            errors.append(f"line {n}: not a {N}-character 0/1 string")
            continue
        ones = tuple(i for i, c in enumerate(line) if c == "1")
        if len(ones) != W:
            errors.append(f"line {n}: weight {len(ones)}, expected {W}")
            continue
        if line in seen_words:
            errors.append(f"line {n}: duplicate word")
            continue
        seen_words.add(line)
        for sub in itertools.combinations(ones, SHARED_MAX + 1):
            other = seen_subsets.setdefault(sub, n)
            if other != n:
                errors.append(f"lines {other} and {n}: share {SHARED_MAX + 1}+ ones, distance < {D}")
                break
        if len(errors) >= 20:
            break
    out["size"] = len(seen_words)
    out["valid"] = not errors and len(seen_words) > 0
    out["errors"] = errors[:20]
    out["tier"] = "invalid" if not out["valid"] else next((t for v, t in TIERS if out["size"] >= v), "below_baseline")
    return out


if __name__ == "__main__":
    print(json.dumps(evaluate(sys.argv[1])))
