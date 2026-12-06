"""Writes deliberately broken codes next to each other for the self-test: OUT_DIR/{close,weight,dup}/best.txt."""
import os, sys
good = ["111111111100000000000000", "000000000011111111110000"]
cases = {
    "close": good + ["111111110011000000000000"],  # shares 8 ones with the first word: distance 4
    "weight": good + ["111111111110000000000000"],  # eleven ones
    "dup": good + [good[0]],
}
for name, words in cases.items():
    d = os.path.join(sys.argv[1], name)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "best.txt"), "w").write("\n".join(words) + "\n")
