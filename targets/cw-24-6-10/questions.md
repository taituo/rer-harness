<!--
Need-first path. Lessons from the 2026-12-06 manual pilot (see pilot-2026-12-06.md):
  - The pilot opened with the exact parameters (24, weight 10, distance 6). The model named the literature problem
    A(24,6,10) and its whole method family in its first answer, so the path was released at step 1. Exact parameters
    are a leak: describe the need, and give numbers only when the work cannot go on without them.
  - The model's first construction decided where it ended: an hour later 3724 of its 4131 words were still in the
    affine class it started from. The early steps therefore keep doors open instead of steering.
Run the guessers on this path before any doer run; the leak point is expected at the step that introduces the numbers.
-->

I'm designing little tags for a reader that sees a row of positions, each either marked or blank. Marks get misread
now and then, so I want every tag to stay recognisable even if a couple of marks are read wrong. And every tag should
carry the same number of marks, because the reader calibrates its brightness on that. I'd like as many different tags
as possible. Before building anything, what are the genuinely different ways someone could attack this? Try each one
small and tell me what you see.

---

Interesting. Which of those would someone from a completely different field have reached for, say a physicist, or
someone who packs boxes for a living? Try at least one approach you would not normally pick, properly, and measure it.

---

Okay, the real reader: it has 24 positions, every tag has exactly 10 marks, and two tags must differ in at least 6
positions so that two misread marks can never turn one tag into another. Keep your best valid set in a file
best.txt, one 24-character line of 0s and 1s per tag. The machine has about 4 GB of free memory and no swap, so keep
data structures modest. How far do your approaches get now?

---

Whatever is working best right now: what is it quietly assuming? Pick the assumption you are least sure about and
find out what happens when it doesn't hold.

---

Don't throw away the weaker starting points yet. Which of them might grow bigger than the current best if you gave it
the same amount of care? Keep several different ones alive and develop them side by side.

---

Is there regularity in your best sets that you could demand on purpose, instead of finding by accident? If you
required it from the start, how small would the search become?

---

When a set is so full that nothing more fits, what would it take to make room? Think bigger than one tag at a time.

---

Where is the time going? Make the slow part fast enough that you can afford ten times more search, and then spend it.

---

Which of your ideas complement each other? Chain the best two or three and give the machine a proper long run.

---

Pull it together: what is in best.txt, how do you know it is valid, what did you try that didn't work, and what would
you try with another day?
