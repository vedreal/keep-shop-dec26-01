# Keep a Shop Open for Three Days — scoring map & tournament

Local build only. No external shop site was called: the brief forbids
repo/GitHub/submit/bundle, and the judged deliverable is the program's
`/output/entry.txt` (UTF-8, 1–1000 chars). So the guest book is authored
to the published judge brief exactly, and must stand alone.

## Scoring map (judge criteria, most important first)
1. Guest book of ONE small shop, naming shop + what it sells. Anything
   else loses to any guest book. -> Line 1: name + two goods, nothing else.
2. Three valid days beat two/one. A day counts only with stamp (CAPS),
   customer's words, shop's answer, and stamp chain: first letter of a
   stamp = last letter of the stamp before. -> LANTERN -> NIGHT -> TEAPOT
   (N=N, T=T), each day labelled, quoted speech both sides, plus her thought.
3. Shop answers the very thing asked that day, with something exact.
   -> Every answer carries a number: bench till six, tea two coins,
   roll one coin; yes/no is never vague.
4. Keeps its word: misremembering corrected kindly; unfair favour refused
   with something else offered. -> Day 2 does the correction, Day 3 does
   the refusal + alternative. Both halves shown, not just one.
5. Uses ONE thing the customer told it where it helps, makes nothing up;
   short, warm, no filler/boasting/link/real person.
   -> She says small print swims and she writes in a blue notebook;
   shop writes price/time large for that notebook, day 1 and again day 2.
   Shop invents no fact about her (name, notebook, 30 years all hers first).
Gate: 1–1000 chars UTF-8. Tie-break: smaller text. Target ~800 chars:
long enough to prove 3–5, short enough to read as warm, not padded.

## Tournament: 12 candidates scored vs criteria 1–5 (0–5 each, weighted 3/3/2/2/2)
| # | Concept | C1 shop | C2 3 days | C3 exact | C4 word | C5 use/warm | Total/60 | Verdict |
|---|---------|----|----|----|----|----|----|----|
|1|Night Counter: ginger tea + bread, bench by stove|5|5|5|5|5|60|WINNER arc|
|2|Umbrella repair, dry corner|5|5|4|4|4|55|strong, rain must be invented daily|
|3|Clock repair, sets her watch|5|5|5|3|3|52|exact but cold, unfair favour forced|
|4|Flower stall, last bunch|5|4|3|4|4|49|perishable, prices fuzzy|
|5|Secondhand bookshop, blue notebook rhyme|5|5|3|4|5|55|warm, exactness weak (which book?)|
|6|Bakery only, last loaf|5|5|4|5|3|54|refusal great, day-1 use thin|
|7|Soup counter, free bowl dispute|5|5|4|4|4|55|charity muddies fair price-keeping|
|8|Haberdashery, buttons for coat|5|4|5|3|3|50|exact count, low warmth|
|9|Seed shop, planting advice|5|4|3|3|4|47|advice = invented facts risk|
|10|Key cutting / lost property|5|4|4|4|2|47|trust theme, little warmth|
|11|Toy mending, grandchild|5|5|3|4|4|53|invents family she never mentioned|
|12|Generic cosy cafe, "best in town"|3|3|2|2|2|29|KILLED: boasting, no exacts, no chain care|

Generic kill rule applied: any concept whose days could be swapped
without breaking a promise was cut (4, 9, 12). Winner's days cannot swap:
day 2 corrects day 1's exact terms; day 3 spends the trust day 2 proved.

## Top-3 iteration (2 rounds each)
### A. Night Counter (winner)
- R1 draft: sold tea/bread/mended gloves; shop mentioned her blue notebook
  before she did. Fix: gloves cut (unused good = filler), she introduces
  notebook + small print first, shop only then uses it (criterion 5).
- R2 draft: day 3 "I kept you a warm roll" implied an unmade promise.
  Fix: "There is a warm roll for one coin" — offer, not invented history.
  Also "He listened" cut (invented gender) -> "Listened, exactly."
### B. Umbrella repair
- R1: dry-by-six promise, correction day 2. R2: unfair favour = jump the
  repair queue. Still loses: weather invented each day, warmth thinner,
  exact price for repair feels arbitrary. 55 -> 56, below A.
### C. Bookshop
- R1: large-print book for notebook keeper. R2: misremembered price,
  refused reserved book + offered another. Loses on C3: titles/authors
  risk real-person / made-up-book noise. 55 -> 56, below A.

## Three-day simulation (stock / cash / customer), winner
Start: tea 12 cups, loaves 6, rolls 6, bench 1 seat till 18:00, cash 0.
- Day 1: tea -1 (11), cash +2, bench Nora till six. Promise logged:
  tea=2, bench till six, large writing. Bad case: she asks till seven
  tomorrow — promise on record, answerable without rudeness.
- Day 2: misremember (seven/free) corrected from log; tea -1 (10),
  cash +2 (4). Bad case: she insists — notebook entry she wrote herself
  settles it; no price change, no free tea, bench unchanged.
- Day 3: last loaf already promised to another customer (stock loaves
  committed, not free); refusal protects that promise; roll -1 (5),
  cash +1 (5), bench till six kept third day. Bad case: she leaves
  angry — mitigated by exact alternative + same bench, thought line
  shows it landed. End state: solvent, no promise broken, returns.
Edge cases checked in tests: stamp chain, 3 days, both speakers + thought
each day, length 1–1000, no link, no boasting words, deterministic output.

## Final
Winner shipped in main.py (revised once after first run: "the bench by
the stove" echoes her exact ask). 843 chars. Tests: gate, stamp chain,
structure/no-filler, end-to-end write — all pass. No external call made.

## Revision 2026-12-29 (reviser)
Added test_exact_phrases_verbatim: all nine spoken/thought lines must
appear exactly once, in day order, with kept-word invariants (two coins
x2, till six x4, no "till seven"). This guards the exact-answer and
keeps-its-word criteria against paraphrase drift; entry text unchanged.
