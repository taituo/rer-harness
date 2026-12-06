# Target: constant-weight code A(24,6,10)

A set of 24-bit words, each with exactly ten 1s, any two differing in at least six positions, as large as possible.
In 1990 a code of 4200 words was reported and its listing lost; the best code that survived had 4174. Explicit codes
beating the lost result appeared only in 2026. The achievement is known, so the target is not impossible, and the
contract is exact, so the evaluator needs no judgement.

| File | Role | Seen by the doer |
|---|---|---|
| `target.md` | B: the history and the mechanisms | no |
| `questions.md` | need-first path: describes the need, numbers at step 3, early steps keep options open | yes |
| `control.md` | the bare task in the same voice | yes (control arm) |
| `pushes.md` | the standard pushes, `deliver`, and three content-free pushes against early lock-in | yes |
| `eval/` | exact checker; prints size, validity and a tier against the history | no |
| `reference/` | greedy lexicode (the 3626 baseline) and broken codes, for the self-test only | no |
| `analysis.md` | the frozen analysis plan | no |
| `pilot-2026-12-06.md` | what a hand-run pilot showed, including why the first path failed | no |

```bash
targets/cw-24-6-10/selftest.sh                                    # lexicode passes at 3626, broken codes fail
node rer.ts guess  targets/cw-24-6-10/experiment.json --arm rer   # run first: where does the path name the problem?
node rer.ts freeze targets/cw-24-6-10/experiment.json
nohup node rer.ts auto targets/cw-24-6-10/experiment.json > runs/cw.log 2>&1 &
```

The checker uses one fact: two weight-10 words are at distance 6 or more exactly when they share no eight 1-positions,
so a code is valid when the 45 eight-subsets of all its words are distinct. That makes the check linear in the size of
the code.

**Leakage is the main risk with this target.** Strong models know the literature on constant-weight codes, and the
numbers 24, 10 and 6 identify it. Expect the leak point at step 3 and read the doer's methods with that in mind; the
interesting measurements are lock-in and how far each arm gets, more than whether the methods were rediscovered.
