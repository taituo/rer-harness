<!--
The known result B. Seen only by the designer, informed observers, scorers and the informed judge. Never by the doer.
-->

A large binary constant-weight code with n = 24, d = 6, w = 10: a set of 24-bit words, each with exactly ten 1s, any
two differing in at least six positions. Equivalently, a packing of 10-subsets of a 24-set in which no two blocks share
eight points.

History, which is why this target exists. In 1990 Brouwer, Shearer, Sloane and Smith ("A new table of constant weight
codes", IEEE Trans. Inf. Theory 36(6)) reported A(24,6,10) >= 4200, but the code listing was lost; the best explicit
code that survived was 4174. In July 2026 Lysenstoen (arXiv 2607.19550) published explicit codes beating the lost
bound, 4214, which the table maintainer polished to 4216. The live table reported 4301 in December 2026 (not verified
by the author of this file).

Mechanisms used for such codes, any of which counts as reaching B:
- prescribed symmetry: require the code to be invariant under a permutation group of the 24 coordinates (for example
  an affine group of order 253 acting on 23 points plus a fixed point), so the code is a union of orbits and the search
  shrinks from about two million words to a few thousand orbits;
- choosing the best compatible set of orbits exactly, as a weighted independent set / set packing over 8-subset orbits;
- coordinate decomposition: split the coordinates, fix part of a good code and repack everything compatible with it;
- local polishing: remove one or two words and insert two or three, or swap single bits with a short memory of recent
  moves.

Note from the 2026-12-06 manual pilot: 4301 = 17 * 253, and a blind reviewer derived "17 orbits of size 253" from the
researcher's transcript without seeing this file.
