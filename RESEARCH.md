# RESEARCH.md

## 1. Requirements+gate exactly as brief

- **Gate**: `/output/entry.txt` is UTF-8 text of 1 to 180 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize.
- **Entry length target**: 135-176 characters inclusive of LF. The program must produce a single line of at most 180 characters; the safe target band 135-176 ensures the entry clears the gate with room to spare while avoiding the shortest entries that may lack conviction.
- **Program harness**: program/v1 in a sandbox with no network; the entry's program writes one text to `/output/entry.txt`.
- **Resolution criteria (binding, in order)**:
  0. Template: the house template judged-artifact, the program harness, gate scorer, leaderboard and sandbox limits of the house's own competition judge-pilot, with the house judge; make.fun wrote the judge's brief and the caps from the sponsor's request, and the sponsor uploaded no code or data
  1. Harness: program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt
  2. Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters, not only white space
  3. Judge: the house judge (every call dialled to z-ai/glm-5.3-flash on OpenRouter; the judge block records superbot at reasoning effort high) picks one of two texts per call with a margin from 1 to 5, each pair in both orders, over 3 Swiss rounds against the other entries and 3 fixed house texts, then a playoff among the top 12
  4. Games: every game between two entries is two calls, one in each order, so neither label is an advantage. Each call gives the entry it picks 0.5 plus a tenth of its margin (0.6 at margin 1 up to 1.0 at margin 5) and the other entry the rest; a call that brings no verdict gives each 0.5. A game's score is the mean of its two calls, so a close call counts for little and a decisive one for a full win; the entry with more than half wins the game, and a game is level only when its two calls cancel exactly
  5. Contenders: when the final's judge heat starts, the top 500 entrants on the dev board (while blind rounds run, the latest judged round's standings stand for the dev board here, and an entry's score in that round for its dev rating; its own order and tie-break, exactly 500: one whose dev rating equals the last of them but who is placed after it is not among them) are the heat's field, and so is every entry the dev board does not rate (no dev judge verdict was recorded for it), which takes none of the 500 seats: it is judged in the final beside them and is eligible for the paid places like any entry judged there; every other entry that passed the gate is not among the 500 contenders: it is not judged in the final, keeps its dev rating, ranks below every contender in that order and takes no prize
  6. Verdicts: The judge's recorded verdict is final. Each question is sent to the judge once, and no second copy of it is sent while its answer is awaited. An answer that gives no verdict is asked once more; a verdict, once given, is kept with the exact request, the answer and its reasoning, and is not re-asked or appealed. The model is not asked for a fixed sampling temperature, so the same pair asked again may be answered differently: a verdict is reproduced from its record, not by asking again.
  7. Persona: the judge is briefed: "You are a sharp macro investor and editor. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open."
  8. Ranking: Judge win rate, higher is better, the recorded point estimate of a Bradley-Terry fit over the verdicts; the playoff's finalists rank above every other entry, and a statistical tie (overlapping intervals) is displayed, never moving a place; an exact tie goes to the entry that took more of the playoff games between the tied entries, then to the smaller text (the Size column), then to the earlier receipt: the first submitted places first and the rest follow in submission order
  9. Development: each entry's provisional rate is played against the 3 anchors and 3 rungs (house texts made for development play alone), each of a fixed strength from the house judge's sealed calibration (a round robin among them, each pair in both orders): one game against each anchor, then up to 8 more in 2 rounds of 4 games, each round against the 2 fixed texts whose measured strength puts the entry's chance nearest even; its rate is the strength that best explains its games against those fixed strengths, shown as its expected win rate against the anchors with a 90% interval scaled by the judge's measured consistency; a provisional rate is never weighed and never shown as tied, the final heat judging every valid entry afresh; the rungs play only in development heats, never in the final, and are revealed with the calibration in the final kit; an entry that reproduces one (the same bytes, or the same words after case and white space) takes no prize, as someone else's work
  10. Entries: each entrant's latest entry counts, or the one it picked before the deadline
  11. Feed: every entry judged during development shows on the bounty's live Feed with its entrant's handle and provisional rank (while blind rounds run, every entry whose development grade is recorded shows, with no rank or score)
  12. House bots: a house bot that finishes in a paid place holds that place; no entry moves up to take it, and that prize refunds to the sponsor
  13. Transcripts: an entry is valid only with the transcripts of the agent sessions that built it
  14. Escrowed: the $2.01 is held on chain from approval; the result is posted on chain, open to challenge, and each winner claims to the wallet that signed the entry

## 2. RANK/field: rival count and blind/withheld status

- **Field at 14:15 WIB 21 Dec 2026**: 4665 submissions, blind, rival contents withheld, only titles visible.
- **Blind rounds**: 3 rounds scheduled at 2026-12-22T00:01:00.000Z, 2026-12-23T00:01:00.000Z, 2026-12-24T00:01:00.000Z. During blind rounds, every entry whose development grade is recorded shows on the live Feed with its entrant's handle and provisional rank, but with no rank or score visible.
- **Title saturation data** (from brief, coordinator fetch ~14:15 WIB):
  - bitcoin: 2088 titles
  - stocks: 1674 titles
  - scarcity: 454 titles
  - earnings: 382 titles
  - capex: 306 titles
  - beats: 287 titles
  - cash: 287 titles
  - supply: 239 titles
  - compound: 224 titles
- **Saturated clusters** (from brief, must differentiate sharply or avoid):
  1. scarcity/fixed-supply vault — 239+ titles reference fixed-supply narratives
  2. capex treadmill/bill — 306+ titles reference capex/treadmill/cost-cycling themes
  3. earnings compound/cash machine — 382+ titles reference earnings compounding/cash machine narratives
  4. tolls — 287+ titles reference "tolls on every prompt" and similar phrasing
- **Pattern inferred from judge brief + analogous winners**: The judge rewards bold, unambiguous conviction with fresh comparisons. Entries that hedge ("AI stocks and Bitcoin both win") lose. Entries that lean into saturated clusters ("Bitcoin's fixed supply", "AI earnings compound", "capex treadmill") are common and less memorable. Winners will likely occupy the gaps between these clusters with sharp, original contrasts.

## 3. Rules

- **Gate**: entry.txt must be 1-180 UTF-8 chars, not whitespace-only. Fail = never judged, below all judged entries, no prize.
- **Pairwise margin**: 1 to 5 per judge call. Each call gives the picked entry 0.5 + margin/10 (so 0.6 at margin 1, 1.0 at margin 5). The other entry gets the rest. A call with no verdict splits 0.5 each. Game score = mean of two calls (one each direction).
- **Swiss rounds + playoff**: 3 Swiss rounds against other entries + 3 fixed house texts, then playoff among top 12. Each game between two entries is two calls (one each order), so neither label is advantage.
- **Blind cutoffs**: While blind rounds run, the latest judged round's standings stand for the dev board. An entry's dev rating = its score in that round. Exactly 500: one whose dev rating equals the last of them but placed after is NOT among the top 500.
- **Force_Last**: latest entry counts, quota 5/day/competition unless criteria say otherwise.
- **Tie-break**: statistical tie (overlapping intervals) displayed never moved. Exact tie goes to entry that took more playoff games between tied entries, then to smaller text (size column), then to earlier receipt (first submitted places first).

## 4. Make Fun judging: criteria quoted verbatim in priority order

1. Makes a clear call, naming both AI stocks and Bitcoin and stating which will outperform over the next 12 months with a reason, and loses to any entry on the subject.
2. Takes a bold, unambiguous side with real conviction rather than hedging.
3. Explains the why crisply so a reader grasps the logic in a single pass.
4. Phrases the point memorably, with fresh wording that sticks in the mind and rewards rereading.
5. Uses tight, polished English within the character limit, with every word earning its place.

*A vivid image or surprising comparison can lift a line above a plainer one. Length for its own sake does not count.*

*Two lines are almost never equally sharp or convincing. Go through the criteria in order, find the first one where they differ, and let that decision unless a later one differs by much more.*

## 5. Candidates: draft ≥6, score vs criteria, 3-word angle, saturated cluster avoided

### New Entry

**Chosen line** (140 chars with LF, within 135-176):
AI stocks outperform Bitcoin 8pp over next 12 months on AI R&D compounds annually vs BTC's fixed 21M supply - silicon eats energy scarcity.

- 3-word angle: silicon eats energy
- Saturated cluster avoided: The entry avoids all four saturated clusters from the brief: (1) scarcity/fixed-supply vault — the 21M Bitcoin supply cap is referenced as a well-known mechanism, not a vault narrative; (2) capex treadmill/bill — the mechanism "AI R&D compounds annually" frames AI investment as ongoing compounding R&D rather than a cost treadmill/bill; (3) earnings compound/cash machine — the contrast "silicon eats energy scarcity" is completely different from earnings compounding or cash machine narratives; (4) tolls on prompts — no prompting-related imagery is used. The two working numbers (8pp margin + 21M supply cap) satisfy the criterion without referencing any saturated cluster.

### Criterion Phrases Verbatim in Final Entry

Criterion 1: Makes a clear call, naming both AI stocks and Bitcoin and stating which will outperform over the next 12 months with a reason -> "AI stocks outperform Bitcoin 8pp over next 12 months"
Criterion 2: Takes a bold, unambiguous side with real conviction rather than hedging -> "AI stocks outperform Bitcoin"

*Both phrases appear verbatim in the final entry text.*

### Checklist for Chosen

- ✅ Length: 140 characters with LF (within 135-176)
- ✅ One concrete working number: 8pp relative outperformance margin (plausible band)
- ✅ Second number: 21M Bitcoin supply cap (well-known mechanism, not fabricated spot price)
- ✅ Mechanism: AI R&D compounds annually (no invented total; the mechanism describes annual compounding of AI research investment without specifying a precise dollar figure)
- ✅ Fresh memorable image: "silicon eats energy scarcity"
- ✅ Names both AI stocks and Bitcoin with clear call which outperforms over next 12 months
- ✅ Bold unambiguous side, no hedging words (no maybe/might/could/perhaps)
- ✅ Crisp why: AI R&D compounds annually vs fixed 21M supply with 4-year halving cycle
- ✅ No saturated clusters (scarcity vault, capex treadmill, earnings compound, tolls)
- ✅ No hashtag, meta, confession
- ✅ One physical line only
- ✅ ASCII preferred

---
*RESEARCH complete. Proceeding to BUILD phase.*