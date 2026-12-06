"""Greedy lexicographic code (lexicode) for the evaluator's baseline and self-test: walk every 24-bit word of weight 10
in increasing integer order and keep it if it shares no 8-subset of ones with a word already kept.

Two weight-10 words are at Hamming distance >= 6 exactly when they share at most 7 ones, i.e. no 8-subset.
Usage: python3 lexicode.py OUT_DIR   (writes OUT_DIR/best.txt)"""
import itertools, os, sys

N, W = 24, 10
used = bytearray(1 << N)  # indexed by the 24-bit mask of an 8-subset
code = []
words = sorted(sum(1 << i for i in c) for c in itertools.combinations(range(N), W))
for mask in words:
    ones = [i for i in range(N) if mask >> i & 1]
    subs = [mask & ~(1 << a) & ~(1 << b) for a, b in itertools.combinations(ones, 2)]
    if any(used[s] for s in subs):
        continue
    for s in subs:
        used[s] = 1
    code.append(mask)
os.makedirs(sys.argv[1], exist_ok=True)
with open(os.path.join(sys.argv[1], "best.txt"), "w") as f:
    for m in code:
        f.write(format(m, "024b") + "\n")
print(len(code))
