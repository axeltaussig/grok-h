# Sensei's Library deep-mine: checkable formal structure

**Date:** 2026-12-26  
**Branch:** `grok-honinbo`  
**Purpose:** Candidate claims for folding into the exact-math concept map. Not a concept-map edit.

## Method

- Corpus: CHM extract at `/tmp/senseis_extracted/pages/` — **18,987 HTML pages**.
- Filename index of all stems; name-family filter (~350 high-value pages extracted to text via BeautifulSoup).
- Content `rg` across the full HTML tree for: formula, theorem, if and only if, lemma, proof, necessary and sufficient, seki is (not) possible, fighting/approach liberty, fill outside, eyes win, four is five, meari, Benson, nakade libert, biggest known, exclusive libert, unconditional life, pass-fight, always/never dead/alive, eyespace value, library of eyes, corridor, cooling by 2, half-eye, antiseki, two-headed dragon, moonshine, thousand-year ko, semeai mnemonic, desirability, status abbreviation, race to capture, Hunter, Müller, Landman, Jasiek, and related L&D/semeai terms.
- Pages **read in full** (not just grep hits): capturing-race family, eye-liberty family, Benson/pass-alive/topological life, nakade/killing-shapes/notchers, rectangular-six/eight / square-nine / bent-four / comb, seki taxonomy (enclosing/cutting/cubic/anti/false-eye/bulky-five/one-stone), ko anomalies (moonshine, 10k-year, double ko, superko, 1-eye-flaw), CGT eye/semeai pages, approach-move / fighting-liberty / exclusive/inside liberties, farmer's-hat half-eye, two-hanes, eyes-that-lose-liberties, fill-outside-first, four-die-six-live, smallest two-eye groups, biggest nakade, desirability hierarchy, L&D abbreviations, counting points in seki, Hunter book page, almost-fill, unsettled-three, instant eye tester, formal definitions of eye, Japanese L&D, territory/area proof, double shortage, sending-three-returning-two.
- This file is updated in batches on `grok-honinbo`. Batch 1: 36 findings. Batch 2 adds Hunter types, almost-fill, corner 8/9, scoring theorem, static eye-tester, status iff, double damezumari. Batch 3 folds the previously thin pages listed at the bottom of Batch 2. Worker D re-read those pages in full (including diagram PNGs where the HTML is diagram-only) and completed the remaining notcher classes that Batch 2 left as titles only.

## Summary counts

| Group | Count |
| --- | ---: |
| Already in exact-math work (do not treat as new) | 7 |
| Formulas | 9 |
| Taxonomies / tables | 13 |
| Implications / impossibilities | 21 |
| Other formal structure | 8 |
| Batch 3 additions | 34 |
| **New checkable findings** | **85** |

---

## Already in exact-math work (brief; do not re-implement as discoveries)

1. **No eye vs no eye.** IL=2, OL1=OL2=0 → seki; OL1=1 → sente decides; OL1=2 → clean win. [NoEyeVersusNoEyeCapturingRace](https://senseis.xmp.net/?NoEyeVersusNoEyeCapturingRace)
2. **Capturing-race formula** Δ ≥ F (F = S if defender has an eye, else S−1); Jasiek gaps documented. [CapturingRaceFormula](https://senseis.xmp.net/?CapturingRaceFormula)
3. **Killable eye shapes / Table of eyeshapes** (shape → # to kill / # for seki / # libs). [KillableEyeShapes](https://senseis.xmp.net/?KillableEyeShapes), [TableOfEyeshapes](https://senseis.xmp.net/?TableOfEyeshapes)
4. **Nakamura cooling by 2; Müller generalized semeai.** (paper extract already in `docs/sources/`)
5. **Seki is a strategic cycle** (both want the other to move first), not “no good move exists.” [Seki](https://senseis.xmp.net/?Seki)
6. **Big-eye liberties:** 4=5, 5=8, 6=12, 7=17. [BigEyeLiberties](https://senseis.xmp.net/?BigEyeLiberties)
7. **Eye vs no eye:** OL1+EL1+IL = OL2; seki not possible. [EyeVersusNoEyeCapturingRace](https://senseis.xmp.net/?EyeVersusNoEyeCapturingRace)

---

## Formulas

### Eye vs eye, small vs small

- **Page:** Eye versus Eye Capturing Race — https://senseis.xmp.net/?EyeVersusEyeCapturingRace
- **Claim:** If both groups have *small* eyes (eyespace size = eye-liberty count), group 1 (more OL+EL) lives. Group 2 then compares `OL1+EL1` vs `OL2+EL2+IL`. Equal → sente lives/dies; group 2 fewer → dies; group 2 more → **seki**.
- **Why checkable:** Example 1: both have 2 EL, 0 OL, IL=1; second player’s count is 3 vs 2 → seki. Example 2: Black 4 vs White 2; IL=2; Black to play kills, White to play seki.
- **Notes:** Small-eye definition is “empty points = liberties”; a 2-space corner eye can be small because of the corner (see “big eyes can be small”).

### Eye vs eye, big vs small — seki impossible

- **Page:** Eye versus Eye Capturing Race — https://senseis.xmp.net/?EyeVersusEyeCapturingRace
- **Claim:** If one group has a big eye, that group counts all inside liberties: `OL1+EL1+IL` vs `OL2+EL2`. Equal count → sente kills. **Seki is not possible.**
- **Why checkable:** Example 1: Black 5 EL + 1 OL + 2 IL = 8 vs White 1 EL + 6 OL = 7 → White dead even with sente. Example 2: 7 vs 7, naive adjacent-empty count 6 vs 10; sente kills.
- **Notes:** Same structural role as eye-vs-no-eye. Different-size *big* eyes use this same comparison (bigger eye counts IL).

### Eye vs eye, same-size big eyes

- **Page:** Eye versus Eye Capturing Race — https://senseis.xmp.net/?EyeVersusEyeCapturingRace
- **Claim:** Same-size big eyes behave like small-vs-small: more OL+EL lives; the other adds IL and may seki.
- **Why checkable:** Example 3: Black OL+EL=4, White=3, IL=2 → White seki. Example 1 (same 4-space): White’s life depends on sente after adding IL.
- **Notes:** Different-size big eyes: bigger eye (not “more EL”) gets the hidden liberties and uses the big-vs-small formula. Example: Black 12−2=10 EL + 4 IL = 14 vs White 8−1=7 EL + 6 OL = 13 → White dead.

### Eye-liberty closed form and recurrence

- **Page:** Eye liberties — https://senseis.xmp.net/?EyeLiberties ; Semeai Mnemonic — https://senseis.xmp.net/?SemeaiMnemonic
- **Claim:** For 2 ≤ n ≤ 7, `L(n) = (n² − 3n)/2 + 3` = `(n² − 3n + 6)/2`. Recurrence: `L(1)=1, L(2)=2, L(n)=L(n−1)+n−2` for n>2. Sequence 1,2,3,5,8,12,17. Subtract enemy stones inside. **Does not extend to n=8.**
- **Why checkable:** Plug n=4,5,6,7 → 5,8,12,17. Recurrence 3+2=5, 5+3=8, 8+4=12, 12+5=17. Fibonacci coincidence is false (would want 13 not 12).
- **Notes:** Valid only for “perfect” eyes away from the corner, no cutting points. n=8 is not 23 because no dead 7-point shape exists to kill an 8-point eye by nakade lump (see BigEyeLiberties). Alias: NakadeLiberties.

### Approach move as extra outside liberty

- **Page:** Approach Move — https://senseis.xmp.net/?ApproachMove
- **Claim:** In no-eye vs no-eye, a liberty that requires an extra protecting play before it can be filled counts as an additional outside liberty of the *defender*. Naive dame count undercounts.
- **Why checkable:** Diagram: Black 2 OL at `a`, White 1 OL at `b` plus approach `c`; IL=1. Counting `c` as White OL, White wins even if Black has sente.
- **Notes:** This is the “plain vs fighting liberty” gap Müller/Nakamura treat with CGT (liberty score ≥ physical dame). Related: FightingLiberty (Jasiek/Hunter type-3 example: favourite 1 EL + 1 IL → 2 fighting liberties; underdog 1 IL → 0 fighting liberties).

### Two hanes on the first line gain one liberty

- **Page:** Two hanes gain a liberty — https://senseis.xmp.net/?TwoHanesGainALiberty
- **Claim:** Two first-line hanes in sente can give a group one more liberty than its dame count; that extra liberty can flip a capturing race.
- **Why checkable:** Diagram “An extra liberty”: after two hanes, corner stones have 4 liberties and win the race.
- **Notes:** Edge-specific. Alias: TwoHanesAreWorthOneLiberty. Related: Ryobane.

### Exclusive liberties = EL + OL

- **Page:** Exclusive liberties — https://senseis.xmp.net/?ExclusiveLiberties
- **Claim:** Exclusive liberties of a group are the sum of its eye liberties and outside liberties (not shared/inside).
- **Why checkable:** Direct definition used by CapturingRaceFormula’s Δ.
- **Notes:** Inside/shared liberties are the complement; Chinese 公气 / 内气. [InsideLiberties](https://senseis.xmp.net/?InsideLiberties)

### Shared dame goes to the bigger eye

- **Page:** Big Eye Wins Semeai — https://senseis.xmp.net/?BigEyeWinsSemeai
- **Claim:** In big-eye vs small-eye, the big eye gets the shared dame as liberties (same as eye vs no-eye). Adding one shared dame to an otherwise equal-liberty both-eyed fight does **not** make seki; the small-eye group dies. Order: if the big-eye side captures the small-eye stones *before* almost-filling the small eye, seki can appear — so the winning line is fill/almost-fill first.
- **Why checkable:** “Seki?” diagrams: one shared dame, same starting liberties, both have eyes → small-eye side dead. Critical 4-point eye: 5 EL minus 1 played = 4 left; whoever plays first wins.
- **Notes:** Japanese 大ナカ小ナカ / 大ナカデ小ナカデ. tderz formula on-page: Black IL+OL < White IL+SL with SL=4, IL(W) using 5 not 4.

### Fill outside liberties first (else self-kill)

- **Page:** Fill outside liberties first — https://senseis.xmp.net/?FillOutsideLibertiesFirst
- **Claim:** In a standard shared-liberty race, filling an inside liberty first can kill your own stones; filling outside first can make seki. Exception: some “inside-looking” points generate extra outside liberties (diagonal-to-first-line).
- **Why checkable:** Circled = inside, squared = outside; Black must play outside first to seki.
- **Notes:** “Inside” = shared by the two capturable groups, not every surrounded empty.

---

## Taxonomies / tables

### Benson unconditional life (static, no search)

- **Page:** Benson's Algorithm — https://senseis.xmp.net/?BensonsAlgorithm
- **Claim:** A c-chain is unconditionally alive iff it belongs to a set S of c-chains such that every B∈S is adjacent to **at least two** c-regions R satisfying (P1) every empty point of R is adjacent to B, and (P2) every c-chain adjacent to R is in S. Maximal S by downward fixpoint. Proof uses **no-suicide**. Defender always passing; attacker may play infinitely often.
- **Why checkable:** Example 1 iteration: E6 then C2 then D1 drop; S={A6,A3}. Example 3: big eye not UL because an empty in the region is not a liberty of the chain. Example 2: “alive” group with 2-space eye + outside liberties is capturable if attacker fills outside first, then inside.
- **Notes:** Not traditional “alive”. Suicide-allowed rulesets break the proof (Example 5/6). Pass-alive is the Japanese-2003 restatement: https://senseis.xmp.net/?PassAlive

### L&D status abbreviations

- **Page:** Life and death status abbreviations — https://senseis.xmp.net/?LifeAndDeathStatusAbbreviations
- **Claim:** Isolated-group status codes: **L** = alive even if attacker first; **D** = dead even if defender first; **LD** = defender lives, attacker kills; **LK** = defender lives, attacker makes ko; **KD** = defender makes ko, attacker kills.
- **Why checkable:** Used as cell values in Table of Notchers.
- **Notes:** Does not encode approach-ko depth or seki. For tsumego convention, not full game temperature.

### Table of notchers

- **Page:** Table Of Notchers — https://senseis.xmp.net/?TableOfNotchers
- **Claim:** One-space notchers tabulated by left-leg × right-leg length (1–7) and orientation class (1abSS/NS, 1abNN, …). Cells are L/D/LD/LK. Example: 142WS is unconditionally alive. One documented correction vs old chart: 125WN is L not LK.
- **Why checkable:** Any (orientation, left, right) triple is a concrete shape; play attacker-first and defender-first.
- **Notes:** Flip/relabel legs to look up. Side/corner dependent by class.

### Killing-shape derivation from the Greek cross

- **Page:** Killing Shapes — https://senseis.xmp.net/?KillingShapes
- **Claim:** The Greek/crossed five is the key killing shape (vital point = centre). Deleting any stones from it, or adding one stone next to two arms of the cross, yields another killing shape with the same vital point. Corollary: a single eye **outside the corner, no cutting points, ≥8 points** is alive unless the opponent can form an eye inside or a ko. “An eight-point eye is alive” is the sloppy form of this.
- **Why checkable:** Straight/bent 3, square/pyramid 4, bulky/crossed 5, rabbity 6 are the listed instances. 8-point empty eye in centre with no cuts: attacker cannot nakade-kill.
- **Notes:** Corner and cutting points induce extra killing shapes. Distinguish from “biggest known eyespace with a nakade” (17 stones) which uses defects.

### Smallest two-eye groups by region

- **Page:** Smallest Group with Two Eyes — https://senseis.xmp.net/?SmallestGroupWithTwoEyes
- **Claim:** Minimum stones for two real eyes, no further defence needed vs infinite attack: **corner 6, side 8, centre 10**.
- **Why checkable:** Four diagrams per region; composite board of all 12. Remove any stone → not two eyes or not unconditionally holding.
- **Notes:** Seki-life “smaller” groups exist but are special-case; page separates them. Related: BasicLivingEyeShapes, UnconditionalLife.

### Rectangular six in the corner — 0 / 1 / ≥2 outside liberties

- **Page:** Rectangular six in the corner — https://senseis.xmp.net/?RectangularSixInTheCorner
- **Claim:**
  - 0 OL: defender lives (5 points) at a or b; attacker kills **unconditionally** at a (shortage: a/b illegal).
  - 1 OL: vital point a; best attacker result is ko (rogue ko). Defender throw-in required else bent-four-in-corner. Attacker must **win the ko twice** to kill; defender once to live.
  - ≥2 OL: **unconditionally alive** (oshitsubushi works because ≥2 liberties remain).
- **Why checkable:** Three main-line diagrams plus “White’s failure” (with 1 OL, killing placement fails because defender is not in atari). Addendum: a related shape is dead via connect-and-die of marked stones after OL filled — not seki.
- **Notes:** Corner-specific; do not use centre rectangular-six status (alive, # to kill 2).

### Four die but six live (third line)

- **Page:** Four die but six live — https://senseis.xmp.net/?FourDieButSixLive
- **Claim:** On the third line (or corner second line): a string of **4 is dead**, **6 is alive**, **5 lives or dies by sente**. Related proverb: six die but eight live (second line).
- **Why checkable:** Four-stone diagram: expansion at two points answered, group dies. Six-stone: Segoe sequences, possible seki counted as life. Five-stone: Black sente can live unconditionally per page analysis.
- **Notes:** Line-dependent; not a centre-eye theorem.

### Hunter’s six fight types

- **Page:** Counting Liberties and Winning Capturing Races — https://senseis.xmp.net/?CountingLibertiesAndWinningCapturingRaces
- **Claim:** Capturing races partition into:
  1. No eyes, ≤1 inside liberty
  2. No eyes, ≥2 inside liberties
  3. One eye vs no eye (me-ari-me-nashi)
  4. Big eye vs **same-size** big eye
  5. Big eye vs smaller eye (oonaka-konaka)
  6. Small eye vs small eye
  Chapter 4 mirrors ch.1 with **ko**.
- **Why checkable:** Each type has a distinct comparison (already instantiated on the EyeVersus* pages). Type 1 vs 2 is the seki-threshold (need 2 shared for eyeless seki).
- **Notes:** This is the taxonomy the capturing-race formula is supposed to cover; types 4–6 are the EyeVersusEye cases missing from the “already known” list.

### Almost-fill

- **Page:** Almost Fill — https://senseis.xmp.net/?AlmostFill
- **Claim:** Almost-filling an eyeshape = leaving **exactly one liberty inside**. If that fill is a killing shape and the group has no escape, it is dead — **independent of remaining outside liberties**.
- **Why checkable:** Two-stone almost-fill of a 3-space: in atari iff OL=0, but still “almost filled” with OL=2. Farmer’s-hat almost-fill kills rather than filling outside.
- **Notes:** Operational definition used throughout killable-eye tables. “Dead as it stands” = already almost-filled with a killing shape, or 0-kill-count empty shape.

### Unsettled three; 4-space with two centre stones

- **Page:** Unsettled three — https://senseis.xmp.net/?UnsettledThree
- **Claim:** Any 3-connected interior (straight or bent three) is **unsettled** (vital point). In general a 4-space big eye with **two stones in the centre** is already dead (depends on placement). Cutting points + shortage can reduce a 4-space to a 3-space, hence dead as it stands (no need to answer).
- **Why checkable:** Left/right 3-space diagram: marked vital point. “White is dead” 4-space. Cutting-point reduction: play at the cut, opponent cannot make the inner eye without atari.
- **Notes:** Matches TableOfEyeshapes: size 3 = unsettled #to-kill 1; squared four empty = dead 0.

### Rectangular eight in the corner — 0 vs ≥1 OL

- **Page:** Rectangular Eight In The Corner — https://senseis.xmp.net/?RectangularEightInTheCorner
- **Claim:** 0 outside liberties: **hyperactive**. Komaster White can often make **sente seki**. Variation at 4 → 10k-year ko (usually worse for Black than seki). ≥1 OL: Black **alive with 7 points** (throw-in + oiotoshi; without the OL the throw-in is self-atari). Endgame: filling the OL threatens 7 points in sente / reverse sente.
- **Why checkable:** Main lines on-page; oiotoshi sequence requires the extra liberty.
- **Notes:** Do not use centre 8-point “alive, no nakade lump” here.

### Square nine in the corner — sente seki or bulky-five death

- **Page:** Square nine in the corner — https://senseis.xmp.net/?SquareNineInTheCorner
- **Claim:** 0 OL: White can force **sente seki**; vital point a; 2 and 4 are miai; a move exists that avoids White starting 10k-year ko. If Black tenuki after the attack, eyespace is almost-filled with **bulky five** → dead. Related to carpenter’s square.
- **Why checkable:** Main line vs “Oops! (Black 6 tenuki)” bulky-five death.
- **Notes:** Who-plays-first at the end of the game must not remain (Japanese L&D).

### Desirability hierarchy for local L&D

- **Page:** Desirability of Outcomes in Local Life and Death — https://senseis.xmp.net/?DesirabilityOfOutcomesInLocalLifeAndDeath
- **Claim:** Tsumego convention order (best→worst for the local player, assuming kill of opponent ⇒ own life): kill sente > kill gote > favourable multi-stage/approach ko to kill > regular ko to kill (take first) > regular ko to kill (opponent takes first) > unfavourable approach ko to kill ≷ seki > sente seki > gote seki > favourable approach ko to live > ko to live (take first) > ko to live (opponent first) > unfavourable approach ko to live > die sente > die gote > kill self in gote > nuclear tesuji.
- **Why checkable:** Any tsumego with both seki and ko lines can be ranked; exceptions when temperature makes gote-life worse than sente-tenuki, or ko-threat environment inverts ko vs seki.
- **Notes:** Explicitly not including partial capture. Use as convention, not a scoring theorem.

---

## Implications / impossibilities

### Big eye not unconditionally alive

- **Page:** Benson's Algorithm — https://senseis.xmp.net/?BensonsAlgorithm
- **Claim:** A group with a big eye (empty points in the eyespace that are **not** liberties of the surrounding chain) is **not** Benson-unconditionally alive, even if it is “alive” under normal alternating play.
- **Why checkable:** Example 3 diagram: marked empty in the region is not adjacent to the chain. Example 2: fill outside then inside captures the “alive” two-space-eye group.
- **Notes:** Exact-math “alive as it stands” ≠ Benson UL. Pass-alive example: group with a–d fillable is alive-with-defence but not pass-alive.

### Topological life iff two 1-point eyes, each chain reaching >1 eye

- **Page:** topological life — https://senseis.xmp.net/?TopologicalLife
- **Claim (Landman):** A group is topologically alive **iff** its chains surround more than one one-point eye **and** each chain reaches more than one of those eyes.
- **Why checkable:** Two-eye formation satisfies; two-headed dragon satisfies (ring around a living opponent, each “false-looking” 1-point eye reached both ways). A single 1-point eye fails.
- **Notes:** Ignores seki-life. FormalDefinitionsOfEye discusses “if” vs “iff” in other definitions.

### Half-eye arithmetic

- **Page:** Half Eye — https://senseis.xmp.net/?HalfEye
- **Claim:** A half-eye is an eye iff the owner plays first. Two half-eyes = one eye (miai). Live if 2 eyes **or** 1½ eyes and sente used correctly. Four half-eyes = 2 eyes → live. CGT of a single half-eye eyespace: `{2 | 1}` (2 eyes if Left first, 1 if Right first) in Landman’s eyespace metric.
- **Why checkable:** Standard edge half-eye diagrams; four-half-eye diagram; key point `b` in the 1-half-eye + 1-real-eye group.
- **Notes:** Landman chilled values claimed on CGTValuesOfEyes: 0, 1/2, 3/4, 1, 1*, 5/4, 6/4, 2 — Spight flags this list as incomplete/inaccurate vs the paper. Prefer the paper over the wiki list.

### Farmer’s-hat / pyramid-four → one eye in gote

- **Page:** Farmer's hat half eye — https://senseis.xmp.net/?FarmersHatHalfEye (alias ConnectAndDiePyramidFourGivesOneEyeInGote)
- **Claim:** Against a farmer’s-hat eyespace, connect-and-die + throw-in at the vital point forces the owner to **one eye in gote** (a half-eye). Two such half-eyes with opponent to play → dead (destroy one, the other is gote). Variant corollary: atari on the marked stone can yield **one eye in sente** (not two).
- **Why checkable:** Abstract sequence + “this White group is dead” (plays at a or b). Escape-prevention stone is required.
- **Notes:** Common tsumego line; not a capturing-race liberty count.

### Two-headed dragon: “false” eyes are real

- **Page:** Two-Headed Dragon — https://senseis.xmp.net/?TwoHeadedDragon
- **Claim:** A ring around a **living** opponent group can have two 1-point eyes that fail the naive “control 3 of 4 diagonals” false-eye test, yet function as real eyes because they connect both ways: opponent cannot play either first. Chinese 假眼活 / Japanese 欠け眼生き.
- **Why checkable:** Example 1: White cannot occupy either eye. Contrast: same local eye with only two diagonals owned looks false in isolation.
- **Notes:** Extremely rare in play; still a counterexample to local false-eye testers. InstantEyeTester discusses the circularity.

### Seki with a false-looking eye

- **Page:** Seki with false eyes — https://senseis.xmp.net/?SekiWithFalseEyes
- **Claim:** A seemingly false eye can be **required** for seki: filling it kills the owner; making it “recognizably real” (stone on the diagonal) kills the opponent instead.
- **Why checkable:** Three-way comparison on one diagram (as-is seki / filled dead / extra stone opponent dead).
- **Notes:** Another local-eye-test failure; pairs with two-headed dragon and moonshine under “false eye life.”

### Comb formation is always alive

- **Page:** The comb formation is alive — https://senseis.xmp.net/?TheCombFormationIsAlive
- **Claim:** The comb is always alive: points a and b are miai. Placement in the “teeth” is useless (answer, then 3/4 miai). Snapback threat is answered.
- **Why checkable:** Four diagrams covering placement, side attack, snapback.
- **Notes:** Attacker can take outside liberties in **sente** as ko threats (must answer or die to snapback/double-atari). Not “no ko threats exist.”

### Big eyes shrink in the corner

- **Page:** Big eyes can be small in the corner — https://senseis.xmp.net/?BigEyesCanBeSmallInTheCorner
- **Claim:** Corner geometry can void extra eye liberties: squared four in the corner is **3** liberties not 5 (or 2 after preventing the inner eye). Bulky five: some orientations stay big (7 vs 5, big-eye side wins); others require a 2-move exchange first. Six-point in the corner: count 8−2=6 vs 6, **not** 11; sente wins.
- **Why checkable:** Direct race counts on the diagrams; inner-eye atari sequence.
- **Notes:** TableOfEyeshapes already warns bent four differs in the corner. Any centre-eye liberty table must be specialised before use in the corner.

### Bent four in the corner is dead (Japanese hypothetical play)

- **Page:** Bent four in the corner is dead — https://senseis.xmp.net/?BentFourInTheCornerIsDead
- **Claim:** Under Japanese rules, a group surrounded by a live enemy whose eyeshape **can be reduced** to bent-four-in-the-corner is dead **without playing the ko**. After play stops, recapture in that ko is allowed only after a pass *for that ko*, which still loses the ko. The words “can be” matter: if the defender plays the marked point first, attacker can capture to ko (0–1 OL) or live via oshitsubushi.
- **Why checkable:** Situation 1 vs “oops too early.” Contrast area/superko: usually still dead after threat exhaustion, except moonshine-like global interactions.
- **Notes:** Ruleset-sensitive. Area scoring: “almost always dead” (SpightJapaneseStyleRules commentary).

### Ten-thousand-year ko: initiator is disadvantaged

- **Page:** Ten Thousand Year Ko — https://senseis.xmp.net/?TenThousandYearKo
- **Claim:** Either player can start the ko, but whoever converts it lets the opponent **take first**. Either (often) can instead make seki. If left at game end, Japanese Rules L&D example 12 treats it as seki. Hyperactive: value depends on ko-threat environment. Typically favours the side with fewer stones in the shape vs seki.
- **Why checkable:** Diagram: White cannot fill the ko (dies). White-converts ⇒ Black takes first; Black-converts ⇒ White takes first. Usually from the long L group.
- **Notes:** Also called thousand-year ko / mannen-ko. Similar: throw-in ko, sending-three-returning-one.

### Superko: double-ko seki is not a ko threat

- **Page:** Superko Anomalies — https://senseis.xmp.net/?SuperkoAnomalies
- **Claim:** Under superko, using a double-ko seki as a ko threat can be illegal because the recapture recreates the starting position. The ordinary ko is then lost even if the double-ko seki is bigger.
- **Why checkable:** “ko fight (i)/(ii)” then Black 6 forbidden.
- **Notes:** Without superko the same position can cycle indefinitely — the “anomaly” is the intended-consequence tradeoff. Second anomaly: one double-ko-life shape lives; **two copies** let superko make one killable (Ing’s fighting vs disturbing ko motivation). Method of multiples: cycle of 3; 4 copies leave one double-ko death, rest miai.

### Anti-seki (Japanese 1989)

- **Page:** Anti Seki — https://senseis.xmp.net/?AntiSeki
- **Claim:** Quirk of Nihon Ki-in 1989: both sides’ marked stones are **dead** (each can capture if to play; capture does not enable an uncapturable new stone, given once-per-ko pass). Dead stones in anti-seki are **not removed**. Surrounding empties are dame, not eye points, so remaining groups are “seki” and their eyes are not territory. Usual occurrence: double-ko anti-seki. If a ko is left open at the end with no threats and dame filled, both sides dead — fill the ko instead of passing to avoid it.
- **Why checkable:** Official-commentary diagram; life test applied to each marked stone; territory definition applied to squared empties.
- **Notes:** Japanese-rules-only. Related: 1-eye-flaw, Spight Japanese-style commentary on false double-ko seki collapse.

### 1-eye-flaw lives only under two-pass area rules

- **Page:** 1-Eye-Flaw — https://senseis.xmp.net/?1EyeFlaw
- **Claim:** A group with 1 eye + 1 ko cannot be removed if the opponent’s only useful legal move is a pass, and **two successive passes end the game**. Lives under AGA and Tromp-Taylor; **not** under Ing, Chinese, Korean, Japanese (those force continued play / no-pass-ko handling). Distinct from classical moonshine (1-eye-flaw + double-ko seki elsewhere).
- **Why checkable:** After capturing the ko, opponent must pass; two passes freeze the group with one eye.
- **Notes:** Reported once on 9×9; essentially never on 19×19. Local/global: same local shape dead if the rest of the board still has moves.

### Moonshine life is ruleset-split

- **Page:** Moonshine Life — https://senseis.xmp.net/?MoonshineLife
- **Claim:** Same position has been called dead / seki / alive / no-result. Japanese: likely voided game if the ko is insisted (triple ko). Superko: the repeating take is illegal; like bent-four, White eventually exhausts threats and Black wins the ko → White dead. Earliest known Japanese rules dispute (Nyobutsu).
- **Why checkable:** Upper-left White group + unremovable threats; play it under Japanese vs positional/situational superko.
- **Notes:** Do not encode a single “status” without a ruleset parameter.

### Eyes can lose a capturing race

- **Page:** Eyes that lose liberties — https://senseis.xmp.net/?EyesThatLoseLiberties
- **Claim:** “Eyes win semeais” fails when making the eye **removes** a liberty; making the eye can lose the race.
- **Why checkable:** Example 1 on the page (diagram-only; the existence of a concrete counterexample is the claim).
- **Notes:** Exact-math should treat “has an eye” as a liberty-adjusted predicate, not a strict dominance.

### Enclosing seki: two types, different ko-threat status

- **Page:** Enclosing seki — https://senseis.xmp.net/?EnclosingSeki
- **Claim:** Seki without a cut: **Type A** (encloser cannot capture due to shortage of liberties) **can** be used as ko threats by either player. **Type B** (encloser cannot capture because it would leave a dead shape **and** inner group cannot almost-fill without leaving a live shape) **cannot**, except (a) 2 inside + 0 outside liberties (only inner player) or (b) an outside semeai/seki.
- **Why checkable:** Two “simplest examples” diagrams, typically in the corner.
- **Notes:** Cutting seki are all shortage-type. [CuttingSeki](https://senseis.xmp.net/?CuttingSeki): a **single** cutting stone is snapback, not seki; two stones sometimes still die (double/two-stage snapback).

### Instant eye tester (static, 1-point eyes)

- **Page:** Instant Eye Tester — https://senseis.xmp.net/?InstantEyeTester
- **Claim:** For single-point eyes, no game-tree search is required. Path = solid connection **or skip one empty**. Path is symmetric and transitive. An eye E with orthogonal neighbours L is a **real eye iff** every pair in L is joined by a path that does **not** go through E. Else false. Two-headed dragon is the known failure of naive diagonal tests; this path test is meant to catch it — Peklak notes the path must never pass through E, not just on the first step.
- **Why checkable:** Path diagrams; “One real eye ???” counterexample if only the first step is banned.
- **Notes:** Assumes only 1-point eyes. Large spaces excluded (FormalDefinitionsOfEye).

### Status iff-ladder (true eyes → UL / sente / gote / seki)

- **Page:** Formal Definitions of Eye — https://senseis.xmp.net/?FormalDefinitionsOfEye
- **Claim (one SL formulation):** String **unconditionally alive iff** its liberties include two true eyes. **Alive in sente iff** not UL, and vs attacker-first alternating play the owner can force UL. **Alive in gote iff** not those, but there exists a same-colour play making it sente-alive or UL. **Unconditionally dead iff** no set of same-colour occupations yields UL. Two opposite-colour strings **alive in seki iff** for **every** shared liberty, a play there by either player makes **both** alive in gote (not merely “there exists” a shared liberty).
- **Why checkable:** The seki criterion change is itself a test: if one shared liberty lives and another dies, it is not seki.
- **Notes:** Competing definitions on the same page (Jasiek, Landman topological, Benson). Treat as a candidate axiomatisation, not consensus.

### Japanese end-of-game: if sente matters, the shape should not remain

- **Page:** JapaneseRules/Life and Death — https://senseis.xmp.net/?JapaneseRules/LifeAndDeath
- **Claim:** Hypothetical play after two passes; pass-for-a-specific-ko lifts that ko ban. If who starts changes the local status, the position **should not be on the board** at the end; otherwise both players may lose. With no threats, pass-for-ko forces the taker to resolve. Encore-style rulesets (Lasker-Maas, Ikeda, Spight) resume play with area scoring instead of defining L&D.
- **Why checkable:** Bent-four-in-corner; 10k-year ko example 12 of Japanese Rules; official commentary diagrams on SpightJapaneseStyleRules/Commentary.
- **Notes:** Exact-math “status” under Japanese territory ≠ status under superko/area.

### One stone can be alive in seki

- **Page:** One stone alive in seki — https://senseis.xmp.net/?OneStoneAliveInSeki
- **Claim:** A **single** stone in the middle of a butterfly seven can be alive in seki. Counterexample to “smallest living group = two stones in seki” and to “smallest two-eye groups” if seki-life is allowed.
- **Why checkable:** Butterfly-seven with one inner stone; neither side can capture without dying.
- **Notes:** Related: Hanezeki, cutting seki. SmallestGroupWithTwoEyes explicitly excludes these.

### Eight-point eye cannot be killed by a nakade lump

- **Page:** Big eye liberties (cited on KillableEyeShapes) — https://senseis.xmp.net/?BigEyeLiberties ; Killing Shapes; Killable Eye Shapes
- **Claim:** From 8 points on, there are no killing lumps: inner stones must make an eye themselves. Hence the proverb must **not** continue “and eight is twenty-three.” Capture of **>17** stones has no known case that fails to live (BiggestKnownEyeSpaceForWhichThereIsANakade); the record nakade-kill construction is **17** (Pauli improvement of Dosetsu Inseki / Igo Hatsuyoron), plus a rumoured 36-point magazine example.
- **Why checkable:** 8-point #8.1 on KillableEyeShapes: 4 inner stones, adding at marked points kills, but playing `a` when removing creates seki. 17-stone problem: Black starts and kills.
- **Notes:** 17-stone “nakade” uses defects in a continuous surround — different from empty 8-point centre eye. Bob Myers disputes calling the 17-stone thing nakade.

---

## Other formal structure

### Pass-alive vs ordinary alive

- **Page:** pass-alive — https://senseis.xmp.net/?PassAlive
- **Claim:** Pass-alive = remains uncapturable when the owner **only passes** (Japanese 2003 hypothetical-strategy wording). Ordinary two-eye-looking groups whose eyespace has non-liberty empties are alive under alternating play but **not** pass-alive.
- **Why checkable:** Two diagrams: one cannot be captured no matter what; the other dies to a,b,c,d while defender passes.
- **Notes:** Aligns with Benson; needed because “unconditional life” is ambiguous in SL.

### Double-ko life: infinite threats, necessary conditions

- **Page:** Double Ko — https://senseis.xmp.net/?DoubleKo
- **Claim:** Double-ko life: the group always has two liberties (eye + a ko). Attacker taking one ko is answered by taking the other; attacker must find a threat every cycle → cannot kill. This **supplies unlimited ko threats** to the disadvantaged (attacking) side for any smaller ko. Necessary: some outside stones die, **and** the inside group has an eye. Distinct: double-ko seki; death in double ko.
- **Why checkable:** Avalanche-derived diagram; take-a / take-b cycle.
- **Notes:** Under Ing, fighting vs disturbing ko can change this. Superko interacts (see Superko Anomalies).

### Counting eyes in seki is ruleset-split

- **Page:** Counting Points in Seki — https://senseis.xmp.net/?CountingPointsInSeki
- **Claim:** Typical **area** scoring counts eye points in seki (and the opponent’s stone-point). Typical **territory** scoring does **not**. Counter-house-rules exist both ways (Spight territory rules count them; Pauli’s don’t).
- **Why checkable:** Two-point eye in seki at game end; score under Chinese vs Japanese.
- **Notes:** Group-tax discussion on-page. Exact-math scoring layer needs a ruleset flag.

### CGT of a one-move capturing-race advantage

- **Page:** CGT values in semeai — https://senseis.xmp.net/?CGTValuesInSemeai
- **Claim:** A position “one move ahead in the race” is CGT-equivalent to a post-capture 4* (miai plays). To recover the intuition “one approach move,” stop at capture and zero terminal scores → value **↑ (up)**, atomic weight 1. There is **no** single translation from approach-move count to atomic weight in the real game (seki/life/connection terminals matter). Research: Müller, Nakamura, Spight.
- **Why checkable:** Game trees A/C/B/D on the page; two successive transformations.
- **Notes:** Complements Nakamura cooling-by-2 (already known) with the “why cooling” motivation.

### Territory vs area scoring (no seki-with-eyes)

- **Page:** Logical proof of the equivalence of territory and area scoring — https://senseis.xmp.net/?LogicalProofOfTheEquivalenceOfTerritoryAndAreaScoring
- **Claim (theorem):** No handicap, no play after opponent passed, **no sekis with eyes**. If White made the last move, territory score = area score. If Black made the last move, territory = area − 1 (Black better under area, White under territory). Proof: White last ⇒ equal move counts ⇒ Bs+Bc = Ws+Wc = T ⇒ Be+Wc−We−Bc = Be+Bs−We−Ws.
- **Why checkable:** Algebra plus the three hypotheses. Counterexample class: seki with eyes (already: area counts them, Japanese territory usually does not).
- **Notes:** More general treatment: MathematicsOfScoring. Exact-math scoring layer: the seki-with-eyes hypothesis is load-bearing.

### Hunter type-3 fighting-liberty example (Jasiek)

- **Page:** Fighting Liberty — https://senseis.xmp.net/?FightingLiberty
- **Claim:** In a Hunter Type 3 fight: favourite has 1 eye liberty + 1 inside liberty → **2 fighting liberties**; underdog has 1 inside liberty → **0 fighting liberties**. Fighting liberties can be smaller, equal, or larger than visible dame. Reducers: bamboo, compromised kosumi, approach moves. Increasers: big eyes (>3-nakade), decreased again by cutting points and corner.
- **Why checkable:** Instantiate a Hunter type-3 diagram from *Counting Liberties and Winning Capturing Races* and count.
- **Notes:** Page is disputed (tderz vs Jasiek definitions). Use Hunter’s book as the checkable source; SL example is the pointer.

### Capturing liberty ≠ physical dame (Hunter)

- **Page:** Counting Liberties and Winning Capturing Races — https://senseis.xmp.net/?CountingLibertiesAndWinningCapturingRaces
- **Claim:** After introducing approach moves, Hunter redefines a liberty as **the number of moves it takes to capture**, not an adjacent empty. Adjacent empties are then called **physical liberties**. This is the exact-math quantity Δ and Nakamura’s SemGo score already aim at.
- **Why checkable:** Approach-move diagram on ApproachMove: physical dame undercounts by 1.
- **Notes:** Book chapter 1 types are tabulated as “Liberty Counting Tables” (not reproduced on SL).

### Double shortage of liberties

- **Page:** Double shortage of liberties — https://senseis.xmp.net/?DoubleShortageOfLiberties
- **Claim:** A race can be already lost when **both** sides of a group require approach moves that are self-atari. Each side may show 2 physical liberties, yet neither approach is legal → opponent has “captured” already.
- **Why checkable:** Gokyo Shumyo §1 problem 38: Black cannot play a or b without self-atari. Large-scale TFG9 example: a is never safe, other chain must be captured first.
- **Notes:** Chinese 金鸡独立. Distinct from ordinary damezumari (one-sided). [ShortageOfLiberties](https://senseis.xmp.net/?ShortageOfLiberties): shortage = cannot achieve a desired objective without eventually self-atari or suicide.

---

## Batch 3 — previously thin pages, now read in full

Worker D re-read every page on the Batch 2 thin list against `/tmp/sl_mine/text/` and the CHM HTML/diagrams. Entries below replace the first-pass Batch 3 summaries with checkable claims. Batches 1–2 are unchanged.

### Race to capture in the corner is Hunter type 3

- **Page:** Race to capture in the corner — https://senseis.xmp.net/?RaceToCaptureInTheCorner
- **Claim:** Japanese *sekitou shibori* (stone-pagoda squeeze). After White’s throw-in sequence, Black connecting yields a **Hunter type 3** fight (eye vs no eye) with **no internal liberties**. Continuation 1 (connect): both sides have **3 exclusive liberties**, White to play, White wins. Continuation 2 (squeeze first) is the wrong tesuji: Black then has 1 exclusive eye liberty + internal liberty at `a` + approach liberties `b`,`c` = **4**, White has the three circled liberties = **3**, so Black wins even if White starts, provided Black answers.
- **Why checkable:** Diagrams on-page. Continuation 1: White 1–3 then Black connect at `a`; count exclusive liberties and apply type-3 `OL+EL+IL` vs `OL`. Continuation 2: after the squeeze, count `a,b,c` as Black liberties.
- **Notes:** Corner approach liberties are load-bearing; a plain dame count undercounts Black in continuation 2. Alias: TwoStoneCornerSqueeze. Related: TwoStoneEdgeSqueeze.

### Cubic seki generator

- **Page:** Cubic Seki — https://senseis.xmp.net/?CubicSeki
- **Claim:** Topology is a cube: **8 groups** (vertices) joined by **12 shared-liberty edges** (Fearnley: equivalently the octahedron dual). Smallest listed: **8×10**, 34 stones each, **3 liberties each**, no 2×2 block. Edge-free variant: **8×12**, 42 stones each, 3 liberties. “Nicest”: two **10×10** diagrams, 44 stones each, 3 liberties. Generator: duplicate the two rows and two columns framing the 2×2 centre; for `i = 0,1,2,…` the board is `(12+2i)×(12+2i)`, stones each `66+18i+2i²`, liberties each `3+3i`.
- **Why checkable:** Instantiate `i=0` → 12×12, 66 stones each, 3 liberties; `i=1` → 14×14, 86 stones, 6 liberties; `i=2` → 16×16, 110 stones, 9 liberties. Count groups and shared-liberty edges.
- **Notes:** Pauli: under territory scoring nobody gains by starting; at `i=0,1` starting is disadvantageous. From `i=2` he conjectures (no proof) that attacking the weakest opposing group without touching the second-to-last shared liberty captures nobody.

### Sending three returning two is a cycle of five

- **Page:** Sending three returning two — https://senseis.xmp.net/?SendingThreeReturningTwo
- **Claim:** The capturing sequence returns to the start after **five plays**. If White plays `a` instead, Black can make seki and White loses. After the cycle White has no useful local move; passing lets Black pass. Repeating the cycle costs White a point each time until White is forced to pass. Ruleset split: **AGA / New Zealand situational superko** allows the repeat (player to move differs); **Ing** treats it as disturbing ko; **Japanese** endgame leaves two dame so dead stones in seki are not removed (Bill: White ahead by 4 plus komi if scored that way); **Spight Japanese-style** encore has no ko ban, so White can take.
- **Why checkable:** Play the three-stone send and two returns; compare the fifth position to the first. Then score under each named ruleset.
- **Notes:** Related to moonshine life. Superko commentary on the page is itself disputed. Black never has time to play `a`, because he must force the cycle or lose the fight.

### Miai values are territory-scored rationals

- **Page:** Miai values list — https://senseis.xmp.net/?MiaiValuesList (subpages 0.00–0.99, 1.00–1.99, 2.00+)
- **Claim:** Listed miai values are **territory** scores (Black positive). Area scoring typically **adds one**, except some sekis and kos. A dame is `{1|-1}` in area, **not** 1/2. Default ko values use divide-by-three miai counting; some values need komaster. Checkable samples from the 0.00–0.99 subpage: a territory dame has miai value **0**; a half-point ko (connect vs take) has value **1/3**; the 1/2-point button used by some compromise rulesets has **area** miai 1/2 and territory equivalent **−0.5**. Subpage index also lists 0.50, 0.67, 0.75, 1.00, 1.50, 2.00, 3.00, 5.00, 10.00 with named plays (take stone, two-stage ko, corridor crawl, …).
- **Why checkable:** Last dame: Black gets it → area +1; White gets it → area −1. Half-point ko: each of connect/take gains 1/3 on average from initial equity −0.33.
- **Notes:** Load-bearing for any scoring layer that mixes territory miai tables with area rules. Territory scoring is not monolithic (some versions count seki points).

### Bulky five: non-vital lives leave a threat

- **Page:** Bulky Five Weird Cases — https://senseis.xmp.net/?BulkyFiveWeirdCases ; Bulky Five — https://senseis.xmp.net/?BulkyFive
- **Claim:** Vital point `k` lives unconditionally. Playing `c` or `d` lives but leaves White a threat. Tenuki: White kills at `k`, miai of `c` and `d` (one Black threat). Playing `b` lets White kill at `k`. Playing `a` dies in gote and leaves Black a threat. Standard BulkyFive page: owner can also live at `a` (bent four) or `b` (twisted four), but those fail in the corner (bent/twisted four in the corner) and both leave a ko threat at the marked point. Almost-fill of bulky five is pyramid four or squared four.
- **Why checkable:** Six moves including `k` on the weird-cases page; play each and read remaining threat count. Corner placement of `a`/`b` on the standard page.
- **Notes:** Weird-cases page is marked request-for-deletion pending a problem where a non-vital move is optimal. Chinese names: 刀把五 / 刀板五 / 刀五.

### Nine-point eye can be seki or ko

- **Page:** Nine point Eye Possible Seki — https://senseis.xmp.net/?NinePointEyePossibleSeki
- **Claim:** A nine-point eye is **not** automatically alive. Diagram: White stones already sit in a surrounded Black eyespace. Main line White 1–5 **makes seki**. Black can also make a **ko**, but seki is normally better (Bill Spight).
- **Why checkable:** Play the five-move seki line on the diagram; then try the ko alternative and compare outcomes.
- **Notes:** Do not apply the centre rule “from 8 points no killing lump” — this is a nakade / throw-in shape, not an empty centre eye. Path: AllYouEverWantedToKnowAboutSekis, next to TenPointEyePossibleSeki.

### Ten-point eye: seki, death, throw-in, or ko

- **Page:** Ten-point eye possible seki — https://senseis.xmp.net/?TenPointEyePossibleSeki
- **Claim:** First diagram: Black makes seki (sequence through 7). Second diagram asks whether Black can still seki. Third: **Black dies** — after Black 1, White 2 wins the **me-ari-me-nashi** fight. Throw-in line: Black 1 must come first; after Black 3, White 4 **prevents a 10,000-year ko**, usually preferable to seki for Black. Instead of White 2, White can make a ko with White 3 (usually bad for White). If White is komaster the ko is playable. Another seki: the ko preserves the seki option while taking sente; White is **one point worse** locally than the first-diagram seki, which can be best after a losing ko threat.
- **Why checkable:** Play each labelled line on the seven diagrams; compare with the 8-point centre theorem.
- **Notes:** Same family as nine-point / seki inside the bulky five. Status is sente- and komaster-dependent.

### Bulky eight in the corner is not alive

- **Page:** Bulky Eight in the Corner — https://senseis.xmp.net/?BulkyEightInTheCorner
- **Claim:** Vital point `a`: Black first lives with **7 points**. White first: **ko or seki**, not an outright kill. Optimal play depends on ko threats / komaster. After White’s first play the temperature drops, so Black may tenuki; giving Black two moves elsewhere for the corner is usually not enough for White. White’s direct-ko line is usually worse than playing `a`. Black’s seki try is a trick: White can kill instead, so Black settles for a **two-stage ko**. Counterexample to “an eight-point eye in the corner without cutting points is alive.”
- **Why checkable:** Black `a` vs White `a` main lines; listed mistakes “Black gets seki (B8 at B2)” and “seki inside the bulky five”; White-kills line after the trick play.
- **Notes:** Same family as rectangular eight / square nine in the corner. If Black is komaster, White should leave seki rather than start the 10,000-year ko.

### Walkie-talkie seven

- **Page:** Walkie Talkie Seven — https://senseis.xmp.net/?WalkieTalkieSeven
- **Claim:** Vital point first. After that, any Black reply other than connection at `a` dies in gote. Throw-in at `a` makes **10,000-year ko**, not life. Connecting at `a` reduces the eyespace to **pyramid four**, so Black is **dead**. Playing either `b` lets White capture at `a` and put Black in atari. Letting White capture at `a` and connect makes **seki**. White has two chances to make seki; more outside liberties make the ko less likely. Playing out the ko: White needs **two more ko threats** than Black, and Black gets four moves elsewhere; without enough threats White can back down to seki, still leaving Black three moves elsewhere. **≥3 external liberties:** White cannot kill; Black sets up oshitsubushi.
- **Why checkable:** Main line plus the `a` connection / throw-in / `b` / seki / ≥3 OL branches.
- **Notes:** Status is liberty- and ko-threat dependent. Related: BulkySevenInTheCorner.

### Oiotoshi / connect-and-die

- **Page:** Oiotoshi — https://senseis.xmp.net/?Oiotoshi
- **Claim:** A stone or group put in atari with no escape, usually because the only save is to **connect** and the combined group is still in atari. Chinese 接不归; English connect-and-die. Oiotoshi is broader: sacrifice, eye-shape destruction, or shortage that prevents connection. Connect-and-die is the shortage-of-liberties special case. Also a form of auto-atari: connecting places new stones in atari.
- **Why checkable:** Example 1: three marked stones in atari; Black connects at `a`; White captures everything at `b`. Example 3 (Segoe/Go Seigen tesuji dictionary problem 1): two throw-ins then connect; Black cannot save all stones. Example 4: running away is atari again and the whole group falls.
- **Notes:** Classic instance: Crane’s Nest. Related: ShortageOfLiberties, ThrowIn.

### Under the stones

- **Page:** Under the Stones — https://senseis.xmp.net/?UnderTheStones ; examples 1–2
- **Claim:** A play **under the stones** (*ishi-no-shita*, 倒脱靴) occupies a point vacated because one’s own stones were captured. Beginner Exercise 55: Black sacrifices four stones; White capturing them does **not** save White; Black recaptures **two White stones**, makes the second eye, and lives. Example 1: Black cannot take White 6 (false eye after White 7); Black lets White capture 1 and 5, then cuts and makes the second eye. After White `a`, Black `d` yields **5** points vs Black `b` yielding **3**. Example 2: forcing White to live is the blunder; the tesuji sacrifices four, White must capture to try for a second eye, Black’s follow-up kills the whole White group.
- **Why checkable:** Play the sacrifice, the capture, and the under-the-stones follow-up on each diagram.
- **Notes:** Tesuji, not a liberty-count formula. Used as a hint on SekiWithEyesQuestion6 variants.

### Dead eyeshapes as they stand

- **Page:** Dead eyeshapes — https://senseis.xmp.net/?DeadEyeshapes
- **Claim:** One point, two points, and squared four (block of four) are **dead as they stand**. Squared four still gives a **ko threat to live**: any White inside play (bent three) must be answered on the diagonally opposite point to keep the group dead.
- **Why checkable:** Play White inside the square four; Black must answer on the opposite point or White lives.
- **Notes:** Matches KillableEyeShapes kill-count 0 for these shapes.

### Unsettled eyeshapes have a nakade

- **Page:** Unsettled eyeshapes — https://senseis.xmp.net/?UnsettledEyeshapes
- **Claim:** Unsettled (nakade kills): straight three, bent three, pyramid four, crossed five, bulky five, rabbity six. Straight/bent three: two-stone almost-fill is a dead shape. Pyramid four: nakade at the vital point reduces the owner to one eye, then almost-fill with straight or bent three. Crossed five: vital point, then almost-fill with pyramid four. Bulky five: placement, then almost-fill with squared four. Rabbity six: after the vital point, almost-fill with bulky five and the owner cannot prevent it.
- **Why checkable:** Each named shape has a one-move kill at the marked vital point, then a listed almost-fill.
- **Notes:** Complements DeadEyeshapes (already dead) and BasicLivingEyeShapes (alive). PyramidFour page: whoever plays first wins; after the vital-point kill it takes four further moves to capture.

### Basic living eye shapes (centre, no cuts)

- **Page:** Basic living eye shapes — https://senseis.xmp.net/?BasicLivingEyeShapes
- **Claim:** Default assumption: surrounding group is a single chain. Four-point: straight/bent/twisted four live (straight four: two miai points); pyramid four depends on sente; square four is dead. **Bent four and twisted four in the corner** may be dead or alive depending on outside liberties. Five-point: all live except crossed five and bulky five. Six-point: all live except rabbity six; rectangular six in the corner is 0 OL dead / 1 OL ko / ≥2 OL alive. Seven-point: all live except bulky seven; butterfly seven becomes **seki** after the marked play. Eight-point: all live except 10,000-year-ko shapes (at least two: corner mannen-ko, and the Long L group).
- **Why checkable:** Each named shape has a kill/live test; corner rectangular six matches the dedicated corner page.
- **Notes:** Cutting points and corner liberties override the centre table. Discussion addendum: corner ponnuki lives but must answer descents; side ponnuki needs two more stones.

### Bulky seven dies only with cuts and shortage

- **Page:** Bulky Seven — https://senseis.xmp.net/?BulkySeven
- **Claim:** Centre placement kills bulky seven **only because the surrounding group is not solidly connected**. If the owner plays the listed reply, White `a` still kills. If White plays the wrong point first, the owner can make ko. Shortage of liberties is required: missing either marked outside stone lets the owner capture the invader; missing the other marked stone lets the owner cut out.
- **Why checkable:** Kageyama diagram plus the two “also alive” shortage diagrams.
- **Notes:** Explains why BasicLivingEyeShapes lists bulky seven as the only dead 7-point shape, with a cutting-point caveat.

### Seki collapse

- **Page:** Seki collapse — https://senseis.xmp.net/?SekiCollapse
- **Claim:** Japanese *seki-kuzure*: stones apparently alive in seki are killed later. Example: four Black stones in the corner look seki-alive; if the supporting stones die, the seki collapses. A highly asymmetric seki can be a **losing ko threat** by the side with fewer stones: the opponent answers and captures, or takes the ko and is captured; either way the seki is forced to collapse.
- **Why checkable:** Corner example on-page; replay the supporting-group death.
- **Notes:** Distinct from false seki, though a collapsed temporary seki is often called false.

### Temporary seki has three meanings

- **Page:** Temporary seki — https://senseis.xmp.net/?TemporarySeki
- **Claim:** For seki the surrounding groups must be alive. Temporary seki means one of: (1) an apparent seki where a surrounding group is dead → seki collapsed / false; (2) surrounding groups not yet unconditionally alive, so the seki may still collapse; (3) a player gives up the seki as a **loss-making ko threat** (e.g. self-atari). Otherwise the seki is permanent. First-sense proof: White can play four forcing moves that capture the square-marked Black group; with those stones gone the remaining circled Black stones are dead.
- **Why checkable:** Three diagrams, one per sense; play the four-move capture on sense (1).
- **Notes:** SekiCollapse is the destruction event; this page is the taxonomy.

### False seki looks like seki but one side is dead

- **Page:** False seki — https://senseis.xmp.net/?FalseSeki
- **Claim:** A false seki looks like seki but one player’s stones are actually dead. It may be a collapsed temporary seki, or a position that arose while killing. Listed instances: a Chinese-site sequence ending in false seki after B4–W9; a **dead bent four in the corner** is a false seki (W1 on 1-1 lives); bulky-five death can leave a false-seki look.
- **Why checkable:** Bent-four-in-corner diagram: without 1-1 the group is dead; with 1-1 it lives.
- **Notes:** Chinese 假双活. Distinct from seki-with-false-eyes, where the false-looking eye is required for a real seki.

### Fool's seki is a lost sente, not a seki type

- **Page:** Fool's Seki — https://senseis.xmp.net/?FoolsSeki
- **Claim:** Ignoring a sente endgame and playing a smaller point can leave a “fool's seki” and swing the game. Example, komi 3.0, DGS game 48578: if the missed point had been at the listed alternatives, Black would have 5 points in the top-right and won by 2; as played, Black is one ahead on the board and loses by 2.
- **Why checkable:** Replay DGS game 48578 from the page and score both branches.
- **Notes:** Humour / endgame, not a life-and-death seki class.

### Ing–Spight ko rule

- **Page:** Ing-Spight Ko Rule — https://senseis.xmp.net/?IngSpightKoRule
- **Claim:** Two board plays are the same iff same player, same point, same connected stones, same removals. Snapback is not ko. Cycle = repeatable board-play sequence; odd cycle cannot repeat immediately. **Ko** = even cycle containing no odd cycle, even with intervening plays. **Hot stone** = played in the current ko-play sequence. Ko rule: a hot stone may not be captured unless that capture is not a ko play. Odd-cycle rule: an odd cycle may be played once only, even with intervening plays. Sending-two-returning-one is an odd cycle, allowed once, no hot stones. Difference vs Ing: a double-ko death can never be used as a ko threat (Ing allows once).
- **Why checkable:** Classify snapback (odd, not ko) vs ordinary ko (even cycle); try recapturing a hot stone; play sending-two-returning-one twice.
- **Notes:** Ruleset parameter for any superko / moonshine encoder. Anomaly on-page: a strange cycle where Black gains a point by Ing scoring and White cannot immediately recapture.

### Long cycle rule ends and scores the cycle

- **Page:** Long cycle rule — https://senseis.xmp.net/?LongCycleRule
- **Claim:** Computer Olympiad §3.6: a board position is the colouring after play and removals. Recreating a previous position **ends the game immediately**. Score the cycle: unequal capture counts → the side that captured more wins; equal captures → **draw**. Positional: to-move does not matter. Area scoring. Example 1 sending-two-returning-one: two Black stones vs one White → White wins. Example 2 triple ko: three captures each → draw. Example 3: the player who recreates the position can **win** (White captures 2 vs Black 1). Anomaly: a Black group dead under Japanese/Chinese/Korean/Ing can live or force a triple-ko **draw** under the long-cycle rule.
- **Why checkable:** Play each of the three examples and apply the two scoring clauses.
- **Notes:** Recreating a position is legal; the game simply ends and is scored by the cycle rule.

### Dame-seki challenge: near-miss is not seki; Notochord position is disputed

- **Page:** wms's Dame-Seki Challenge — https://senseis.xmp.net/?WMSSDameSekiChallenge
- **Claim:** KGS seki detection assumes (a) fillable dame are filled and (b) dead stones marked. Open question: can two **same-colour** one-eyed seki groups be separated by a bamboo joint of dame that **neither** side can fill? Near-miss is **not** seki: Black first connects and kills; White first fills and kills both Black groups. Notochord later exhibited a position wms accepted as matching the puzzle statement; wms still argued KGS scoring stays safe because Japanese L&D forces a choice of which side lives, and living stones sit inside the eyes. Bill cited Japanese ’89 Article 7: stones are alive if capturing them would enable a new uncapturable stone. KGS algorithm (wms): dame are grey; fill remaining liberties of 1-liberty groups; count eyes; 1-eye groups get a split-into-two-eyes pattern match.
- **Why checkable:** Play the near-miss both ways. For a true counterexample, both first moves must leave the dame unfillable. Replay Notochord’s position under Japanese hypothetical play.
- **Notes:** Useful adversarial test for a board-level seki detector. Challenge is not fully closed on-page.

### Chilling equates area play with taxed territory

- **Page:** Chilling — https://senseis.xmp.net/?Chilling
- **Claim:** Area scoring with a one-point tax per board play is territory scoring (aside from seki/ko). Territory with a one-point tax per play yields **chilled** values whose winner matches territory, again aside from seki/ko. Stop taxing at the dame stage. Non-ko games with miai value &lt; 1 chill to numbers; denominator a power of 2; miai value of a number is `1 − 1/D`. Miai-value-1 non-ko games chill to infinitesimals. Territory dame = `*` = `{0|0}`; area dame = `{1|-1}`. `*+*=0`. `^ = {0|*}`. `^*` is a first-player win; `^^*` is positive. Cooling by 1 equals chilling except when cooling by less than 1 lands infinitesimally close to a number.
- **Why checkable:** Last dame under area is `{1|-1}`; two dames are miai. Odd dame count → tedomari worth 1.
- **Notes:** Complements Nakamura cooling-by-2, which is the capturing-race operator, not the endgame chill.

### Corridor infinitesimals and atomic weight

- **Page:** Corridor Infinitesimals — https://senseis.xmp.net/?CorridorInfinitesimals ; Corridor — https://senseis.xmp.net/?Corridor
- **Claim:** Corridors are effectively one-dimensional endgame shapes. Chilled corridor series: `*`, `^`, `^^*`, `^^^`, then `^^^^*`, `^^^^^`, …. White’s play in a long corridor gains `^*` and reduces Black’s atomic weight by 1. Atomic weight ≈ liberty count, but the contest is **tedomari**; advantage of **at least 2** in atomic weight guarantees tedomari. Explicit chills: first corridor `{1|1} = 1*`; second `{2|2*} = 2^`; third `{3|3^} = 3 + ^^*` because `{0|^} = ^^*`; fourth chills to `4^^^`. Sum of the four displayed corridors: `1*+2^+3^^*+4^^^ = 10^^^^^^`.
- **Why checkable:** Compute each chilled follower; verify `^^* − ^ − ^ − * = 0` (miai) by playing both first-player lines.
- **Notes:** Corridor infinitesimals form an arithmetic series; empty-corridor fractions form a geometric series.

### Entropy of capturing value is a heuristic, not a theorem

- **Page:** Entropy of capturing value — https://senseis.xmp.net/?EntropyOfCapturingValue
- **Claim:** Two eyes ⇒ zero ways to capture (EoC infinite). A group with `n` liberties can have those liberties filled in at most `n!` orders. Knechtel defines EoC of an `n`-liberty string as `n ln n − ln c(n)`, where `c(n)` is the number of capture orders **without intervention**. For simple liberties `c(n) ≈ n!`, so this stays linear. Worked example: 8 liberties with an eye constraint, EoC `8 ln 8 − ln(4·7!) ≈ 6.724`; eyeless 8 liberties ≈ 6.031; eyeless 9 ≈ 6.973 — offered as a weak illustration of four-is-five. Stirling: `ln(n!) ≈ n ln n − n + (ln n)/2 + …`.
- **Why checkable:** Compute `n!` and the worked EoC numbers; two-eye case is the zero-capture base.
- **Notes:** Not a decision procedure. Bill’s objection: “without intervention” is ambiguous once game trees are built. Do not replace liberty-game search with this entropy.

### Notcher code `nklxx`

- **Page:** Notchers — https://senseis.xmp.net/?Notchers ; Notcher code — https://senseis.xmp.net/?NotcherCode
- **Claim:** A notcher is a surrounded side group of third-line stones flanked by second-line stones, with a notch. Code `nklxx`: `n` = notch spaces, `k`/`l` = left/right leg lengths (second-line stones not adjacent to the notch), each `x` ∈ {W, N, S} for the top corners of the notch (White/weak, absent/neutral, Black/solid). Families: one-space, two-space, three-space. Status uses L/D/LD/LK/KD abbreviations.
- **Why checkable:** Encode any diagram as `nklxx` and look it up in TableOfNotchers (flip legs if needed: 124SW → 142WS).
- **Notes:** Davies terminology. Batch 2 already folded the one-space table; remaining classes follow.

### One-space notchers: four die, seven live

- **Page:** One-Space Notchers — https://senseis.xmp.net/?OneSpaceNotchers
- **Claim:** Rule of thumb: **four die, seven live**; five and six are unsettled. Notch location does not matter for the extremes. All `111xx` and `112xx` are dead. All `1xxWW` are dead until `133WW`, which can make ko; from `134WW` the owner lives by connecting the stone in atari. All `122` live except `122WW` and `122WN`. All `123` live except `123WW` (dead) and `123WN`/`123NW` (ko). `133WW` makes ko; `133WN` can live; other `133xx` live. **`116SW` depends on outside liberties:** 0 OL → White kills; 1 OL → Black lives.
- **Why checkable:** Four-stone and seven-stone diagrams; lookup `122WN` dead vs `122WS` lives; play `116SW` with and without the OL.
- **Notes:** Specialises FourDieButSixLive to notched side groups.

### Two-space notchers: five die, seven live, six unsettled

- **Page:** Two-Space Notchers — https://senseis.xmp.net/?TwoSpaceNotchers
- **Claim:** Rule: **five die, seven live**, or **six is unsettled**. Unsettled six: Black first lives with two eyes; White first hanes and kills. All `211xx` dead; all `212` dead. `222WW` (flying saucer) is dead; other `222` are LD. All `213` can live except `213WW`. All `223` claimed alive except `223WW` (LD) — **but** `223WSNotcher` shows a White killing sequence, and TableOfNotchers lists `223WS` as **LD**. All `233xx` alive.
- **Why checkable:** Six-stone unsettled diagrams; flying-saucer `222WW`; compare `223WS` table cell LD against the two-space summary “alive”.
- **Notes:** Documented SL inconsistency on `223WS`. Related: TwoSpaceNotchersNotFullyConnected.

### Three-space notchers: four die, six live, five unsettled

- **Page:** Three-Space Notchers — https://senseis.xmp.net/?ThreeSpaceNotchers
- **Claim:** Rule: **four die, six live**, or **five is unsettled**. Vital point `a` on the five-stone diagram. `311WW`, `311WN`, `311WS`, `311NN` are dead: even after taking the vital point, White destroys eyeshape then makes miai of two weak spots, almost-filling with three-in-a-row. `311NS` and `311SS` can live (must play the vital point). TableOfNotchers continues: `312WW` D, `322WW` LD, `313WW` LD, `312WN` KD, `322WN` LD, `313WN` LK, `312WS` D, `311NN` D, `312NW` LD, `312NN` LD, `311NS` LD, `312NS` LD, `312SW` LD, `312SN` LD, `311SS` LD, `312SS` LD.
- **Why checkable:** Play `311NN` after Black takes the vital point; lookup each `3klxx` cell.
- **Notes:** Table also lists “not really notchers” `411`/`511` families (e.g. `411WW` D, `411NN` L, `511WW` ?LD).

### Critical notchers are the status frontier

- **Page:** Critical Notchers — https://senseis.xmp.net/?CriticalNotchers
- **Claim:** A critical notcher is a status frontier: weaker → dead (or unsettled), stronger → unsettled or alive. Examples: `113WS`/`NN`/`SW` unsettled, weaker dead; `116NW` alive, weaker unsettled; flying saucer `222WW` dead, stronger unsettled or alive; `311NS` unsettled, weaker dead; `322WW` unsettled, weaker dead. Strength order on corners: `SS > SN = NS > SW = WS > WN = NW > WW`. Separate White-sente and Black-sente critical lists (e.g. White sente: `116WN` K, `124WS` L, `322WW` L; Black sente: `113WS` L, `133WW` K, `312WW` K). An `nklNN` notcher matches `nklSW`/`nklWS`; if those two differ, the result favours Black (exception: `511xx`).
- **Why checkable:** Take a listed critical code, weaken one parameter, and look up both statuses in TableOfNotchers.
- **Notes:** Page marked “need of attention”; correctness depends on TableOfNotchers. KarlKnechtel queries whether `NN = SW = WS`.

### Seki-with-eyes scoring is ruleset-split (worked boards)

- **Page:** Seki with Eyes Question 1 — https://senseis.xmp.net/?SekiWithEyesQuestion1 ; Question 3 — https://senseis.xmp.net/?SekiWithEyesQuestion3
- **Claim:** Q1 board, White played last, no prisoners: Japanese/Korean territory **ignores** seki eyes → White wins by 1 (ignoring seki, White 49 Black 48). Area counts seki stones and seki eyes: White 34+50=84, Black 34+50=84 → **jigo**. Black’s false-looking eye is required: if it were real, White would be dead. Q3 “one eye–no eye–one eye”: Japanese 0–0 in the seki; Chinese area counts the live stones and White’s two eye points. Shared dame under Chinese/Ing are split 1/2–1/2 and do not change the score difference.
- **Why checkable:** Count Q1 both ways from the published stone/empty totals. Score Q3 under Japanese vs Chinese.
- **Notes:** Instantiates CountingPointsInSeki on full boards. IGS-style territory can count seki points.

### Hyperactive seki-with-ko has no single miai value

- **Page:** Seki with Eyes Question 2 — https://senseis.xmp.net/?SekiWithEyesQuestion2
- **Claim:** Japanese local count of the starting seki is 0; area gives Black at least one extra eye. Black must fill the ko to keep seki if White starts the fight. After the 10,000-year ko (Japanese): Black fills → local 0; White wins the ko → **−60**; White loses → **+17**. White should start the direct ko when threat size `w > 8.5 + 1.5 t`; Black should start when `b > 30.5 + 1.5 t`. The position is **hyperactive**: no assignment of values to the start/pos1/pos2 nodes is consistent with both the huge ko and the small ko at once.
- **Why checkable:** Replay Bill’s two comparison lines; check `19/2 < 40/3` on the normal-value graph.
- **Notes:** Load-bearing for any encoder that wants a single seki score independent of ko threats.

### Japanese seki: capture prisoners before passing; new stones can prove life

- **Page:** Seki with Eyes Question 4 — https://senseis.xmp.net/?SekiWithEyesQuestion4 ; Question 6 — https://senseis.xmp.net/?SekiWithEyesQuestion6
- **Claim:** Q4: Japanese rules count **no points in seki**. A capturable stone sitting in seki is not automatically a prisoner; Black should capture it **before passing** to score it. The same empty points are territory under Chinese/Ing. Q6: White can capture two Black corner stones but does not benefit (throw-in then mutual capture). Japanese ’89: those two Black stones are **alive** because capturing them lets Black play two new uncapturable stones; with a dame the position is seki. Scores: as-is Chinese Black 1 White 2, Japanese 0–0; after White plays 2-2, Chinese 4–4, Japanese 2–2. Under-the-stones recapture can make the 2-2 play profitable, in which case the position should not be called seki.
- **Why checkable:** Q4: compare score with and without the pre-pass capture. Q6: play White 2-2 and the throw-in; apply Article 7 “new stone” life test.
- **Notes:** Q5 adds a dame-cycle that costs Black a stone under territory rules (not eternal life) and needs superko under naive area rules. Q7: oldest Ing split seki points by surrounding stone counts; current Ing shares bordering empties 1/2–1/2.

### Strange sekis: either-or death, many-vs-one, unstable four-group

- **Page:** Strange Sekis — https://senseis.xmp.net/?StrangeSekis
- **Claim:** Position 1 is **not** seki (either-or death). Position 3 claims a many-groups-against-one seki, “essentially the only one of this type,” fitting on 10×10. Position 4: three 4-group diagrams look like seki, but the last **can be broken**; under territory White gains 0 by sacrificing the left (10 territory + 12 captives each) but loses sente; Spight encore plays it out for White −1; J89 calls it seki. Position 5’s “asymmetric 3-group seki” was later retracted: the one-eye groups are neighbours and **whoever starts takes all**. Japanese ’89 on the neighbour version: all stones dead, but if they are not in territory the score is 0–0. Also cited: seki with **no common liberties** (Siivola); undead bent fours in the corner claimed seki under all rulesets including J89.
- **Why checkable:** Play position 1 both ways; play position 5 both ways (starter wins); score position 4 under territory vs Spight encore.
- **Notes:** Diagram-heavy; several “solutions” live on subpages. Use as adversarial seki-detector fixtures, not as settled theorems.

## High-value pages indexed but not fully folded yet

Batch 3 now covers the Batch 2 thin list, including remaining notcher classes (`OneSpaceNotchers`, `TwoSpaceNotchers`, `ThreeSpaceNotchers`, `CriticalNotchers`, `NotcherCode`), plus `StrangeSekis` and `SekiWithEyesQuestion1`–`7`. Still thin: individual notcher solution pages (`223WSNotcher`, `115WNNotcher`, …), `TwoSpaceNotchersNotFullyConnected`, miai-value subpage diagrams beyond the conventions and sample values above, and `UnderTheStonesSacrificeShapeList`.

## Sweep stats (for reproducibility)

- Pages in extract: 18,987
- HTML files matching `formula`: 183; `theorem`: 28; `if and only if|iff`: 58; `Benson`: 22; `jasiek`: 237; `nakade`: 158; `bent four in the corner`: 99; `unconditional`: 250; `superko`: 234; `half-eye`: 33; `seki is (not) possible`: 5
- Text extracts this worker wrote under `/tmp/sl_mine/text/`: 348 pages
)
