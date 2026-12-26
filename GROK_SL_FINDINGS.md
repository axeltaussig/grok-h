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

## Batch 4 — remaining thin items, now read in full

Worker H read every remaining thin item from Worker D’s list against the CHM HTML, text extracts, SGF, and diagram PNGs. Batches 1–3, the summary table, and the Batch 3 remainder list above are unchanged. This batch adds **31** checkable findings (running new-checkable total if counted with Batch 3’s 85: **116**).

Pages read in full for this batch: all 29 individual notcher solution pages (`113WS` … `322WW`), aliases `222WNNotcher` / `Notcher` / `CriticalNotcher`, `TwoSpaceNotchersNotFullyConnected`, supporting `SixDieButEightLive` / `EightOnTheSecondLine` / `FlyingSaucerShape`, `MiaiCounting`, `MiaiCountingRatioExplanation`, `MiaiValue`, `HalfPointKo`, `RealHalfPointKo`, `ValueOfAMonkeyJump`, the three miai-value catalogues (`0.00–0.99`, `1.00–1.99`, `2.00 and more`) including first diagrams of every listed value, `MiaiValuesList/Discussion` corrections, `UnderTheStonesSacrificeShapeList` plus its discussion, and `UnderTheStonesProblem8` as the cited bent-three example.

### 113WS is unsettled; weaker one-space notchers are dead

- **Page:** 113WS notcher — https://senseis.xmp.net/?113WSNotcher
- **Claim:** `113WS` is a **critical notcher**. Black lives by playing the vital point `a` (the first-line point under the notch). Anything weaker is dead. The same holds if the two marked corner stones are inverted (`113SW`) or both empty (`113NN`). TableOfNotchers cell: **LD**. The page then asks which of first-line points `a`–`g` are White killer moves, and does **not** print the answer.
- **Why checkable:** Diagram: left leg 1, right leg 3, one-space notch, left corner White, right corner Black. Play Black `a` vs White first. Repeat with corners inverted / empty. Lookup `113WS` = LD.
- **Notes:** Matches CriticalNotchers: `113WS` or NN or SW unsettled, weaker dead. Killer-move quiz is an open reading exercise on-page.

### 115NN: Black can live, White can make ko, Black has a free threat

- **Page:** 115NNNotcher — https://senseis.xmp.net/?115NNNotcher
- **Claim:** Several Black moves live (see `115NS`), but White can make **ko**. The ko sequence assumes Black cannot escape with the stone later marked `B4`. Whether `W7` can start the ko depends on the circled White stone. Even though White takes the ko first, Black has a **free ko threat**, so White must find the first threat. Table: **LK**.
- **Why checkable:** Play the seven-move ko start; remove the circled White stone and retry `W7`; after White takes, play Black’s free threat.
- **Notes:** Contrast `115NS` (alive, table L) and `115WS` (LK).

### 115NS is alive even if White takes the vital point

- **Page:** 115NSNotcher — https://senseis.xmp.net/?115NSNotcher
- **Claim:** The `115NS` notcher is **alive**. If White takes the vital point, she still cannot reduce Black’s eyespace enough to kill. TableOfNotchers / Emeraldemon rewrite: **L**.
- **Why checkable:** White first at the vital point, then try to shrink the eyespace; Black still makes two eyes.
- **Notes:** Stronger than `115NN` (LK) by one solid corner.

### 115WN is the six-die / eight-live frontier

- **Page:** 115WN notcher — https://senseis.xmp.net/?115WNNotcher ; Six Die But Eight Live — https://senseis.xmp.net/?SixDieButEightLive
- **Claim:** `115WN` is a **critical notcher**. Black lives by descending at `a`. This is a corollary of **six die but eight live**: six connected second-line stones die, eight live, seven are unsettled, provided the group is firmly enclosed and has no eyes; external liberties do not matter. Anything weaker than `115WN` is dead. Table: **LD**.
- **Why checkable:** Descend at `a` and count the resulting second-line length against the 6/7/8 proverb. Weaken a leg or corner and look up D.
- **Notes:** SixDieButEightLive aliases include EightOnTheSecondLine, used by `116NN`/`116NW`.

### 115WS: Black lives, White makes ko

- **Page:** 115 WSNotcher — https://senseis.xmp.net/?115WSNotcher
- **Claim:** Page asks “Alive, unsettled (with or without ko) or dead?” and answers with two diagrams: Black plays and lives; White first makes **ko**. Table: **LK**.
- **Why checkable:** Black first at the left first-line descent lives. White first at the same point, Black blocks, White can start ko.
- **Notes:** Same LK class as `115NN`, different corner pattern (WS vs NN).

### 116NN and 116NW live because eight on the second line live

- **Page:** 116NNNotcher — https://senseis.xmp.net/?116NNNotcher ; 116 NWNotcher — https://senseis.xmp.net/?116NWNotcher
- **Claim:** `116NN` is **alive** because eight on the second line live. `116NW` is **alive as it stands**, same proverb. CriticalNotchers: `116NW` alive, anything weaker unsettled. Table: both **L**.
- **Why checkable:** Count second-line stones on each diagram (legs 1+6 plus the notch chain). White first cannot prevent two eyes.
- **Notes:** `116NW` is the WN-chart cell at row 6, column 1 (flip of `161WN`).

### 116WN: White at best makes ko; winning the ko leaves straight four

- **Page:** 116WNNotcher — https://senseis.xmp.net/?116WNNotcher
- **Claim:** White can at best make **ko**. If Black wins the ko, after the `a`–`b` exchange he has a **straight four** eyespace. Table: **LK**. CriticalNotchers White-sente list marks `116WN` **K**.
- **Why checkable:** White first on the left first line; Black blocks; White plays the third-line cut. After Black wins the ko and the `a`–`b` exchange, count four empty points in a row.
- **Notes:** Weaker than `116NW` (L) by swapping N/W on the two corners.

### 116WW lives with sente; White’s natural killers are the two ends

- **Page:** 116WW notcher — https://senseis.xmp.net/?116WWNotcher
- **Claim:** `116WW` can live. Anything stronger also lives. Anything weaker is dead. Black 1 lives. White can start at many places to kill, but 1 and `a` are “natural born killers.” Another example of **six die but eight live**. Table: **LD**. CriticalNotchers Black-sente list: `116WW` **L**.
- **Why checkable:** Black first at the left vital point lives. White first at the same point, or at `a` on the right first line, kills.
- **Notes:** WW is the weakest corner pair; length 1+6 is exactly the eight-live threshold once Black plays.

### 122WS is unsettled; empty corners stay unsettled; weaker is dead

- **Page:** 122WS notcher — https://senseis.xmp.net/?122WSNotcher
- **Claim:** Critical notcher. Black lives at vital point `a`. If the two marked notch corners are empty (`122NN`), the same holds. Anything weaker (shorter legs, a weak and an empty corner) is dead. Table: `122WS` **LD**, `122NN` **LD**.
- **Why checkable:** Black `a` vs White first. Compare `122WN`/`122WW`, which OneSpaceNotchers lists as dead.
- **Notes:** OneSpaceNotchers: all `122` live except `122WW` and `122WN`.

### 124WS is alive; White’s vital-point attack dies by connect-and-die

- **Page:** 124WS notcher — https://senseis.xmp.net/?124WSNotcher
- **Claim:** Critical notcher. Black is **alive**. Anything weaker is unsettled. If both notch corners are empty, the shape is still alive. Proof line: White starts at vital point `a`; `B6` catches White in **connect-and-die**. The `W3`–`B4` exchange is futile. Black does **not** get shortage of liberties. Table: **L**. CriticalNotchers White-sente: `124WS` **L**.
- **Why checkable:** Play White `a`, Black replies, through `B6`; White’s connecting stone is still in atari / cannot escape.
- **Notes:** Flip lookup: `142WS` is the same cell (row 4, column 2 of the WS chart).

### 133NN gives White sente seki; 133SS gives only gote seki

- **Page:** 133 NN Notcher — https://senseis.xmp.net/?133NNNotcher ; 133SSNotcher — https://senseis.xmp.net/?133SSNotcher
- **Claim:** `133SS` lives; vital point `a`. If White plays there, the continuation is **seki**, because the eyeshape can only be almost-filled with living shapes. `133NN` compared with `133SS`: White gets seki in **sente**. After `W5`, a White play at the `B6` point would make miai of `a` and `b` to create a cutting point in the eyespace. Table: both **L** (Black lives even if White first, via seki).
- **Why checkable:** Play White at `a` on each diagram; on `133NN` check whether White keeps sente after the seki sequence; on `133SS` check that the almost-fill is a living shape.
- **Notes:** Status abbreviation L here includes seki-life, not only two-eye life. L&D encoders that treat seki as unsettled will disagree with the table.

### 133WS lives; White first yields gote seki; 133WN does not

- **Page:** 133 WSNotcher — https://senseis.xmp.net/?133WSNotcher
- **Claim:** Critical notcher. Lives; anything weaker is unsettled. Vital point `a`. If White plays there, Black lives with seki in **gote**. If the corner is not solid (`133WN`), that sequence fails: White can atari at `W5` and play `a` next. Table: `133WS` **L**. OneSpaceNotchers: `133WN` can live; `133WW` makes ko.
- **Why checkable:** White `a` on `133WS` → gote seki. Repeat on `133WN` and play the atari at `W5`.
- **Notes:** Corner solidity is load-bearing for the seki line.

### 213WN is unsettled; `a` or `b` lives; a wrong follow-up starts ko

- **Page:** 213WN notcher — https://senseis.xmp.net/?213WNNotcher
- **Claim:** Unsettled **critical** notcher. Anything weaker is dead. Black `a` or `b` makes life. Playing `a`: after `B1`–`W2`–`B3`, Black can live at either circled point. Playing `b` makes two sure eyes at the circled points. After `B1`–`W2`, `B3` on the third line is a mistake: White descends, shortage of liberties, then a **ko** for the group. After White’s sagari, `a` is the only way to live **without** ko. Table: **LD**.
- **Why checkable:** Play `a` and `b` life lines; play the mistaken third-line `B3` and the ko continuation; play White sagari then Black answers other than `a`.
- **Notes:** Two-space analogue of the one-space critical frontier. Related reading: Beginner Exercise 280.

### 214NN is alive; 214NW is ko if White starts

- **Page:** 214NN notcher — https://senseis.xmp.net/?214NNNotcher ; 214NWNotcher — https://senseis.xmp.net/?214NWNotcher
- **Claim:** `214NN` is a critical notcher: Black lives, anything weaker is unsettled. No interesting White attack to refute. Slightly weaker `214NW`: White `W1` gives **ko**; Black to play lives. Inferior Black replies die by shortage at `a`, by too-small eyespace, or by `W3`; one line is **seki**. Table: `214NN` **L**, `214NW` **LK**.
- **Why checkable:** White first on `214NW` starts ko. Black first lives. Play each listed inferior reply.
- **Notes:** NN vs NW is exactly the alive / ko split on the two-space list.

### 214SW and 215SW kills fail when the marked chain has a liberty

- **Page:** 214SWNotcher — https://senseis.xmp.net/?214SWNotcher ; 215SW Notcher — https://senseis.xmp.net/?215SWNotcher
- **Claim:** `214SW`: if the marked chain has **no liberties**, `W1` kills the notcher. Table: **LD** (Black first lives). `215SW`: published killing sequence; if the marked Black stones have a liberty such as `a`, the **snapback** no longer works and Black is **alive**. Table still lists `215SW` as **LD**.
- **Why checkable:** Play `W1` on `214SW` with and without liberties on the marked chain. Play Dieter’s killing sequence on `215SW`; add liberty `a` and retry the snapback.
- **Notes:** Table cells assume the default enclosed notcher. Outside liberties override LD toward L, same pattern as `116SW` and `223WS`.

### 215NW is listed alive; one engine once reported ko

- **Page:** 215 NWNotcher — https://senseis.xmp.net/?215NWNotcher
- **Claim:** Page asks status and shows Var 1 **Alive**. Text: “Apparently, Go tools finds a ko.” Bill, 24 March 2006: Go Tools Online declares Black **alive** and plays `W1` in variation 2. TableOfNotchers: `215NW` **L**. First diagram caption on the page is mislabelled `125NW`; the SGF is the two-space `215NW` shape.
- **Why checkable:** Play Var 1 alive line; play Var 2 and compare with the table cell L. Confirm the SGF notch is two spaces, not one.
- **Notes:** Treat the old “ko” report as a disputed engine result, not as the table status.

### 222WN / TwoSpaceNotchersNotFullyConnected: live unless both ends are White

- **Page:** Two Space Notchers Not Fully Connected — https://senseis.xmp.net/?TwoSpaceNotchersNotFullyConnected ; alias 222WN notcher — https://senseis.xmp.net/?222WNNotcher
- **Claim:** So long as `a` is **not** occupied by White, Black can live if Black plays first. Vital point `b`. White placement at the first-line point fails: after Black’s reply, `a` and `b` are **miai**, two eyes. Against White’s hane, only one Black reply lives. Wrong replies: (1) descent lets White placement, exchange, connect; Black shortage, cannot form the top eye; (2) careless first-line play lets White tesuji, sente atari destroying one eye, then the other; (3) other first-line play lets White placement, sente cut aiming at three stones, then kill; (4) descent lets White hane aiming at two stones, then placement; Black tries to divide, White connects, shortage, cannot defend the second eye at `b`. If the **two squared White stones** occupy both ends, Black is **dead** even with extra outside liberties — the flying-saucer shape `222WW`. Table: `222WN` **LD**, `222WW` **D**.
- **Why checkable:** Black first at `b` with `a` empty: miai two eyes. Play each of the four wrong lines. Occupy both ends with White and confirm death (FlyingSaucerShape attempts 1–5).
- **Notes:** “Not fully connected” means the surrounding White chain is incomplete at `a`. Flying saucer requires: both weak spots White, both second-line ends blocked, and those blockers connected to the rest of White. Circled liberties are not critical.

### 223WS is LD: White kills with 0 outside liberties, Black lives with 1

- **Page:** 223WSNotcher — https://senseis.xmp.net/?223WSNotcher
- **Claim:** **No outside liberties:** `W5` kills; Black cannot play `a` because of shortage. Another line: White almost-fills the eyeshape with a **farmer’s hat** at `a`. **With outside liberties:** if Black has one at `a`, he can play `B6` and make a second eye. TableOfNotchers: `223WS` **LD**. TwoSpaceNotchers summary “all 223 alive except 223WW” is the inconsistency Batch 3 already flagged; this solution page is the resolution: default enclosed `223WS` is LD, and one OL upgrades it to L.
- **Why checkable:** Play the five-move kill with 0 OL; play the farmer’s-hat almost-fill; add OL at `a` and play `B6`.
- **Notes:** Same OL-override pattern as `116SW`, `214SW`, `215SW`, `312WS`.

### 311NS lives at the vital point; White at best makes sente seki; 311NN is dead

- **Page:** 311NS notcher — https://senseis.xmp.net/?311NSNotcher
- **Claim:** Critical notcher. Black lives at vital point `a`. Anything weaker is dead. White can at best make **seki in sente**. Black must patch shape at `B7`. That is why slightly weaker `311NN` is **dead**: after the same sequence White has one of two marked points to create a cutting point. Table: `311NS` **LD**, `311NN` **D**. Cited: Gokyo Shumyo Section 1 Problem 29.
- **Why checkable:** Black `a` lives. White first: play the sente-seki sequence and `B7`. Repeat on `311NN` and take the remaining marked cut.
- **Notes:** ThreeSpaceNotchers: `311` dead except `311NS` and `311SS`.

### 312SS: vital point `a`; hane variant is still dead by a different White first move

- **Page:** 312SS Notcher — https://senseis.xmp.net/?312SSNotcher
- **Claim:** Black lives at vital point `a`; White must play there to kill. If Black expands eyespace, White builds an **eye in the stomach**; either White completes that eye, or if Black prevents it White almost-fills with **bulky five**. One hane line yields only **gote seki** and reverts to `311SS`. With an extra Black hane on the first line: the no-hane killing sequence fails (`B6` captures `W1` and makes the second eye); another line is seki with miai `a`/`b`; oshi-tsubushi stops a bulky-five kill; **but** a different White first move still kills, with `B4` and `W5` miai. Other Black replies neither save the group nor make seki. Table: `312SS` **LD**.
- **Why checkable:** Black `a` vs White `a` on the plain shape. Add the first-line hane and play both the failed old kill and the new White kill.
- **Notes:** Hane changes the tesuji, not the LD status, on the published lines.

### 312WS is dead with 0 outside liberties and ko with 1

- **Page:** 312WS Notcher — https://senseis.xmp.net/?312WSNotcher
- **Claim:** As dead as `312WW` **if Black has no external liberties**; otherwise Black can get a **ko**. Main line: Black first invites ko, then expands; White throw-in reduces the eyespace to an almost-fill with three. Six White options are diagrammed; option 3 reduces to `222SS` with White first, killed by hane. Option 4’s kill uses `W6` only because Black has no external liberties (playing for a second eye would be self-atari). With one external liberty, that attack fails: Black can play the second-eye point safely; Black first then makes ko. `a` may be a local ko threat if escape to the centre is possible. Table: `312WS` **D** (default, no OL). CriticalNotchers Black-sente: `312WS` **K**.
- **Why checkable:** 0 OL: play each White option through the kill. 1 OL: replay option 4; Black makes the second eye. Black first with 1 OL: ko.
- **Notes:** Table D is the 0-OL reading. CriticalNotchers K is the Black-sente / possible-ko reading. Both are on SL; OL is the parameter.

### 312WW is dead: after Black’s first move, `a` and `b` are miai to kill

- **Page:** 312WWNotcher — https://senseis.xmp.net/?312WWNotcher
- **Claim:** White can kill. After Black 1 and White 2, `a` and `b` are miai to kill. After a different Black first move and White 4, `a` and `b` are again miai to kill. Table: **D**. Diagram captions on the page say `133WW`; the SGF is the three-space `312WW` shape (legs 1 and 2, both corners White).
- **Why checkable:** Play each Black first move; take one miai point and confirm the other still kills.
- **Notes:** Caption mislabel is on-page; lookup by diagram, not by the `133WW` caption. `133WW` is a different (one-space, ko) notcher.

### 313WN is diagram-only; table status LK

- **Page:** 313WNNotcher — https://senseis.xmp.net/?313WNNotcher
- **Claim:** The page is a single diagram and the code `313WN`, with no prose solution. TableOfNotchers: **LK**. CriticalNotchers: alive, anything weaker unsettled; White-sente list `313WN` **L**; Black-sente implied by LK (defender lives, attacker makes ko).
- **Why checkable:** SGF: three-space notch, legs 1 and 3, left corner White, right corner empty, plus two outside White stones. Play Black first (should live) and White first (should be able to start ko).
- **Notes:** Do not invent a prose line the page does not have. Status comes from the table and CriticalNotchers.

### 322WN is LD; 322WW is the unsettled critical frontier

- **Page:** 322WN notcher — https://senseis.xmp.net/?322WNNotcher ; 322WW notcher — https://senseis.xmp.net/?322WWNotcher
- **Claim:** `322WN`: Black can live and White can kill (three diagrams, no extra prose). Table: **LD**. `322WW`: critical, **unsettled**. Reducing the notch or the tails makes it dead (`222WW` flying saucer, `312WW`). Improving a marked notch point gives `322WN`. White `W3` can lead to **ko**; if Black answers on the wrong point, `W5` kills. Another line: `a` and `b` are miai. Table: `322WW` **LD**. CriticalNotchers White-sente: `322WW` **L**.
- **Why checkable:** Play the three `322WN` diagrams both ways. On `322WW`, Black first lives; White first kills; play the `W3` ko line and the miai line.
- **Notes:** `322WW` is the three-space analogue of flying saucer: weakest corners, still unsettled rather than dead because the legs are 2+2.

### Miai value is swing divided by local tally

- **Page:** Miai counting — https://senseis.xmp.net/?MiaiCounting ; Miai counting - ratio explanation — https://senseis.xmp.net/?MiaiCountingRatioExplanation
- **Claim:** For a position whose value does not depend on ko threats, miai value `M = C/T`. `C` = count(Black first) − count(White first). `T` = local-tally(Black first) − local-tally(White first), where local tally is Black stones played minus White stones played. Gote ⇒ `T=2`; sente ⇒ `T=1`. Double sente ⇒ `T=0`, miai value **not computable**. Worked gote: counts 3 vs 1, each play gains 1, `M=1`. A 1-point sente and a 1-point gote have the **same urgency**. Miai values add and compare directly; deiri values do not. Area (Chinese) miai counts are consistently **one higher** than territory miai counts. Pass worth 0 or less (down to −1 by territory) when unconstrained. Stable follower: smaller miai value than the original position; process stops at scorable positions.
- **Why checkable:** Recompute the gote example: `(3−1)/2 = 1`. Convert any catalogue territory value by adding 1 for area, except seki/ko.
- **Notes:** Alias pages `MiaiValue` / `miaivalues` redirect here. Batch 3 recorded territory-vs-area conventions; this is the formula those catalogues instantiate.

### Half-point ko is miai 1/3; real half-point ko is 1/2, or 7/12 if Black is komaster

- **Page:** Half-point ko — https://senseis.xmp.net/?HalfPointKo ; Real Half Point Ko — https://senseis.xmp.net/?RealHalfPointKo
- **Claim:** Ordinary half-point / minimal ko: win vs lose differs by **1** point and **3** moves (each player wins once, then the winner takes), so miai value **1/3**. Extra ko cycles do not change that: each capture-threat-answer cycle uses equally many moves. Real half-point ko: White winning gets 3 local points, Black winning leaves White 2, difference 1 point over 2 plays ⇒ miai **1/2**. Same 1/2 with no threats or with White komaster. If **Black is komaster**, that second real-ko diagram has miai **7/12**: Black fills leaving a 1/2-point play (result −1/2) vs Black wins the ko (result +2/3); two plays differ by `1/2+2/3=7/6`, so `M=7/12`. If Black were komonster the catalogue says **0.75**.
- **Why checkable:** Count 1 point / 3 moves on a minimal ko. On the real ko, score White-win vs Black-win. Replay the Black-komaster lines and compute ` (2/3 − (−1/2)) / 2 = 7/12 `.
- **Notes:** Catalogue 0.33 section is the ordinary ko; 0.50 includes “real half point ko”; 0.58 includes “real half-point ko, B komaster”.

### Catalogue 0.00–0.99: every listed territory miai value

- **Page:** Miai Values List / 0.00 to 0.99 — https://senseis.xmp.net/?MiaiValuesList%2F000To099
- **Claim:** Territory values, Black positive. Full index and checkable content:
  - **−0.50 (−1/2):** take the 1/2-point button. Area miai 1/2 because `(1/2 − (−1/2))/2 = 1/2`; territory equivalent **−0.5**. Buttons are not used with territory scoring; the −0.5 is the consistency conversion (playing a dame is area 1 / territory 0; button is 0.5 less).
  - **0.00:** territory dame / neutral point; miai pair (either first, same result); ko-threat `teire`.
  - **0.33 (1/3):** connect ko / take ko; hidden ko (initial count 0.67; points 1 and 2 miai); make ko (initial 8.67); take ko in sente (initial 5.67); make ko (2) / (2a). Ambiguous hidden-ko position: miai 1/3, Black can take one stone and threaten sente connect without local gain; thermographic blue mast to temperature **1 2/3**.
  - **0.50 (1/2):** take away / defend potential point; take stone (initial 1.5); take away potential territory; jump; under-the-stones sacrifice (initial −2.5; after `B3` corner worth −2; White captured 3 Black stones but Black can claim `W2`; if White komaster she can ko to protect `W2`, Black gets 3 moves elsewhere); prevent sacrifice (White gets 2 Black stones + 1 territory); real half-point ko; real half-point ko with W komaster.
  - **0.58 (7/12):** make damezumari, then 0.33 at `a`; make territory plus, then 0.50 at `a`. Swing = 1 at the circled point + `0.50−0.33=0.17` in the corner in gote ⇒ **0.58**. Real half-point ko with B komaster; B komonster would be 0.75.
  - **0.67 (2/3):** take away potential point and set up ko capture; defend / prevent; defend / set up; take stone to set up ko (ambiguous); make ko; take two stones; take away potential territory (i)(ii); take three stones.
  - **0.75 (3/4):** corridor crawl, take away potential point.
  - **0.83 (5/6):** defend and set up 0.67; take away potential point; sente take stone leaving 0.67; reverse sente save stone leaving 0.50; protect and threaten 0.67.
  - **0.88 (7/8), 0.94 (15/16), 0.97 (31/32):** corridor crawls / one more number. Gap to 1 halves: `1−3/4=1/4`, `1−7/8=1/8`, `1−15/16=1/16`, `1−31/32=1/32`.
- **Why checkable:** For each listed value, play the named first move on the catalogue diagram and confirm the follower’s remaining miai value where the page states one (0.58 → 0.33 or 0.50; 0.83 sente → 0.67; reverse sente → 0.50). Corridor lengths 3,4,5,6 match 0.75, 0.88, 0.94, 0.97.
- **Notes:** First diagrams of 0.75/0.88/0.94/0.97 are one-point corridor entries of increasing depth. Under-the-stones 0.50 entry is the scoring face of the tesuji in Batch 3.

### Catalogue 1.00–1.99: every listed territory miai value

- **Page:** Miai Values List / 1.00 to 1.99 — https://senseis.xmp.net/?MiaiValuesList%2F100To199
- **Claim:**
  - **1.00:** capture and make point; capture and take away potential point; first-line hane-connect; defend two stones; capture two stones (`W2` takes back); defend one point and atari two stones; treasure at the end; threatens bigger ko; threatens to threaten bigger ko; protects; two-stage ko. Discussion: the two-stone capture some readers scored 0.92 is **1.00 and ambiguous**.
  - **1.06 (1 1/16):** enter / protect small room. Discussion game tree: D=−0.5, C=−1.25, B=−2.125, A=−1.0625, so the mover gains **1.0625**. A reader’s 1.125 used a false 1/2-point follow-up; the follow-up is a 0.75 corridor crawl.
  - **1.08 (1 1/12):** take away point, gain point, plus; later `B3`–`W6` is sente (1.00).
  - **1.17 (1 1/6):** capture and take away potential territory.
  - **1.25 (1 1/4):** crawl on 2nd line; next play worth 0.50.
  - **1.33 (1 1/3):** take away nearly three potential points; later `B3`–`W4` ambiguous (0.67).
  - **1.40 (1 2/5):** three-stage ko.
  - **1.42 (1 5/12):** take stone and take away potential territory; protect; next play 1.17.
  - **1.47 (1 15/32):** enter / protect 3-deep 2-width corridor; later `B4`–`W5` is a 1-point ambiguous exchange.
  - **1.50 (1 1/2):** defend one stone; capture one stone; save stone (later sente); take 2 stones (later White sente 1.00 at `a`).
  - **1.58 (1 7/12):** connect (reverse sente); taking at `a` is 0.5 worse; next play 1.42.
  - **1.67 (1 2/3):** save stone + point, make ko; two “ko capture forces connection” diagrams; make a point and take away more than two; next play 0.33.
  - **1.73 (1 47/64):** enter / protect 4-deep 2-width corridor; later 1-point ambiguous exchange.
  - **1.75 (1 3/4):** defend / capture one stone; “don’t capture one stone” next play 1.50; atari 2 stones next play 1.50; protect territory and take away half point, then sente 1.00.
  - **1.83 (1 5/6):** first-line throw-in where connection is not sente; next capture for both sides worth **4/3**.
  - **1.92 (1 11/12):** capture three stones. Discussion: Andre’s tree value is **1 11/12**; Karl’s 1.98 = `2−1/48` is the unrounded alternative. Bill: the play is **gote**; capturing three even leaving a stone in atari is bigger than capturing that stone back.
- **Why checkable:** Play each first-move diagram. Recompute 1.06 from the published tree (`1.0625`). Recompute 1.92 as `1+11/12`. Check 1.25 → next 0.50, 1.42 → next 1.17, 1.83 → next 4/3.
- **Notes:** 1.47 and 1.73 are the 2-width corridor pair (depth 3 then 4). 1.00 hane-connect was added after a discussion “oversight”.

### Catalogue 2.00 and more: sente follow-ups jump the value

- **Page:** Miai Values List / 2.00 and more — https://senseis.xmp.net/?MiaiValuesList%2F200AndMore ; Value Of A Monkey Jump — https://senseis.xmp.net/?ValueOfAMonkeyJump
- **Claim:**
  - **2.00:** defend/capture two stones; take stone save stone; crawl width-two corridor (infinite White territory to the right; **ambiguous**; later ambiguous 1.00).
  - **2.08 (2 1/12):** take away territory.
  - **2.12 (2 1/8):** crawl on 2nd line; next play 1.25.
  - **2.33 (2 1/3):** take small corner.
  - **2.67 (2 2/3):** corner 1-2 connection; take a small corner (even Black komaster, `B2` is as big and sente); sente; take stone, points.
  - **2.92 (2 11/12):** defend four.
  - **3.00:** second-line hane **double gote** (after `B1`–`B3`, later `W6` ambiguous); defend/capture three stones; connect with sente (`B1` creates ko threats); connect with sente (ii) (`W2` tesuji); save one second-line stone; capture one stone with gote follow-up; first-line hane-connect sente for one side.
  - **3.08 (3 1/12):** atari; later sente 1.58, still later sente 1.00.
  - **3.17 (3 1/6):** connect.
  - **3.33 (3 1/3):** capture/save one stone with gote follow-up in the corner; next play 1.67.
  - **3.46 (3 11/24):** connect; Black `a` is overplay by shortage of liberties; White replies at the `B1` point.
  - **3.50 (3 1/2):** connect one, cut off two.
  - **4.00:** second-line hane **with sente follow-up**. If `B5`–`W8` is sente and White can block, worth **one point more** than double gote (3.00).
  - **4.17 (4 1/6):** reply to monkey jump; continue from monkey jump (infinite White territory right).
  - **4.42 (4 5/12):** monkey jump; prevent monkey jump (same assumption).
  - **4.50 (4 1/2):** descent; HolIgor “requires verification.” Capture-one-stone discussion: if Black must answer `a` at `b`, value 4.5 if Black `c` later sente, **5.5** if White hane-connect at `c` later sente. Value at least 4.5.
  - **5.00:** second-line hane with sente follow-up **for both sides**. Save one second-line stone; capture one with sente follow-up, W must avoid ko (`W4` elsewhere; assumes W cannot play the ko point).
  - **5.42 (5 5/12):** from value of a monkey jump; `B2` tenuki; later sente 3.00. Assumes infinite White territory right and sufficiently large Black territory left.
  - **10.00:** second-line hane with sente follow-up both sides. dnerra: if **neither** side can block the first-line hane, value is **7**; clamp may fail. Bill: if monkey jump is an 8-point sente, the descent is worth **10** (after reverse sente Black has gained 2).
  - Footnote: crawling the second line for 3 points is **not** the catalogue value; values assume correct play. Inferior plays discussed on DoInferiorPlaysHaveValues.
  - Monkey-jump page (Engels/Spight): if White’s hane-connect is not sente, monkey jump ≈ **4 2/3**; if sente, ≈ **6 2/3**. Bill: the starting diagram is unlikely to make the monkey jump sente in the first place.
- **Why checkable:** Compare 3.00 double-gote hane with 4.00 one-sided-sente follow-up (+1) and 5.00 two-sided-sente follow-up (+2). Play 3.46 and try Black `a` (shortage). Score 4.50 both `c`-sente hypotheses (4.5 vs 5.5). Check 10 vs 7 vs 8 against the three blocking assumptions.
- **Notes:** 4.50 is explicitly unverified on-page. 10.00 depends on whether the opponent can block. Do not treat proverb “monkey jump is 8 points” as a constant.

### Under-the-stones sacrifice shapes: edge, corner, centre, and point-only cases

- **Page:** Under The Stones Sacrifice Shape List — https://senseis.xmp.net/?UnderTheStonesSacrificeShapeList ; discussion — https://senseis.xmp.net/?UnderTheStonesSacrificeShapeList%2FDiscussion
- **Claim:** Sacrifice shapes that lead to *ishi-no-shita*:
  - **Edge:** bent four; stupid four (= squared four); **three plus one** — if the three marked stones are captured, the lonely stone can cause shortage of liberties, allowing under the stones (goproblems 438).
  - **Corner:** another bent three (goproblems 2003). Bent three in the corner: Black picks up **0.5** point (point tesuji, not eye tesuji).
  - **Centre:** bent four with a cutting point (goproblems 4907). Empty-triangle oiotoshi: captured empty triangle can give an under-the-stones-ish capture, **but** Black must remove an outside liberty after White captures. Black can still connect even if White captures the 3 stones. DrStraw: better for Black to play back into the centre of the 3 stones than to fill an outside liberty; shape effect same, White’s result worse.
  - **Lead-in shapes:** farmer’s hat (goproblems 3360) — unkx80: that problem’s sacrifice is actually **bulky five**, a generalization of squared four. Bulky five. Bent three (rare; example Under The Stones Problem 8, “White to kill”). Bent five (goproblems 3748).
  - **Generalization (unkx80):** sacrifice stones may be bent four or stupid four, optionally plus stones in the `x` direction or beyond.
  - **Bill:** only non-nakade stupid-four example he knows is in the corner, and it is about **points**, not an eye. If point-only shapes count, the list is endless: bent seventeen is a **2/3-point Black sente**, or **1 2/3** if White is komaster. Charles’s snapback misread is, per Bill, a stupid-four sacrifice (circled stones), not a capturing shape. Nakade under the stones is possible but not usually called tesuji.
  - **Discussion (Bill):** exact shape of the captured stones is not necessarily the key; a shape list can be neither comprehensive nor finite on arbitrary board size.
- **Why checkable:** Match each named SGF to the caption (edge bent four; 2×2 squared four; three-plus-one with three squares + one stone; corner bent three; centre bent four with cut; empty triangle). Play bent-seventeen: Black 1–White 2 on the first line; second diagram continuation; score 2/3 vs 1 2/3 by komaster. On empty-triangle, omit the OL removal and confirm the tesuji fails.
- **Notes:** Batch 3 folded the tesuji definition and Examples 1–2. This list is the shape taxonomy. Problem 8 is diagram-only on the problem page; solution lives on a subpage not required to state the bent-three existence claim.

### Notcher status is a function of code, sente, and outside liberties

- **Page:** synthesis of the solution pages above with TableOfNotchers / CriticalNotchers
- **Claim:** Checkable decision procedure used by the solution pages: (1) encode `nklxx`, flipping legs if needed; (2) look up L/D/LD/LK/KD; (3) if the page or table marks OL-dependence, recompute with 0 vs ≥1 outside liberties (`116SW`, `214SW`, `215SW`, `223WS`, `312WS`); (4) critical codes are the frontier under the partial order `SS > SN=NS > SW=WS > WN=NW > WW` and longer legs/notch; (5) `nklNN` matches `nklSW`/`nklWS`, and if those two differ the result favours Black, except `511xx`. Documented SL mismatches to keep: `223WS` summary vs table (resolved by OL); `125WN` old chart LK vs current L; `215NW` engine ko vs table L; `312WW` page caption `133WW`; `215NW` page caption `125NW`; table `126WN` cell `?`; CriticalNotchers `223WN ?`; `133xx` table L includes seki-life.
- **Why checkable:** Pick any solution-page code, look up the table, play attacker-first and defender-first, then add one OL where the solution page says OL matters.
- **Notes:** Individual solution pages are the proof objects for the Batch 3 class rules. A classifier that ignores OL or seki-life will disagree with SL on the listed codes.

## High-value pages still not fully folded after Batch 4

Batch 4 folded Worker D’s remainder: individual notcher solution pages, `TwoSpaceNotchersNotFullyConnected`, the three miai-value catalogues, and `UnderTheStonesSacrificeShapeList`. Still available if a later worker continues: `MiaiValuesList/Discussion` game trees beyond the corrections cited above, `UnderTheStonesProblem1`–`11` solution subpages, `DoInferiorPlaysHaveValues`, and remaining `?` table cells (`126WN`, `223WN`, `511WW`, `511WN`).

## Batch 4 sweep stats

- Individual notcher solution pages in extract: 29, plus aliases `222WNNotcher`, `Notcher`, `CriticalNotcher`
- Miai catalogue diagrams: every indexed value from −0.50 through 10.00 had its section text read; first SGF of each value rendered
- Sacrifice-shape SGFs read: 16
- `TwoSpaceNotchersNotFullyConnected` SGFs read: 8, including the dead two-square-marker diagram
)

## Batch 5 — Nakamura paper, read page by page

Batch 4 already folded Worker D’s remainder: individual notcher solution pages, `TwoSpaceNotchersNotFullyConnected`, the three miai-value catalogues, and `UnderTheStonesSacrificeShapeList`. The Batch 4 remainder list (miai discussion trees, Under the Stones problems 1–11, leftover `?` table cells) is optional SL depth, not the Round 3 Worker J assignment. This batch therefore switches source, as `NEXT_TASKS.md` Round 3 Worker J requires: Teigo Nakamura, *Counting liberties in Go capturing races*, Games of No Chance 3, MSRI Publications Volume 56 (2009), pp. 177–196. Batches 1–4, the summary table, and the earlier remainder lists are unchanged. This batch adds **21** checkable findings (running new-checkable total if counted with Batch 4’s 116: **137**).

Source read: the public PDF of the paper (20 letter pages = book pp. 177–196), rendered page by page. The repo extract `docs/sources/nakamura-counting-liberties-capturing-races.txt` is the same paper, but its text layer drops book pp. 181–184 (Figures 3–6, the terminal-score process, cooling-by-2, and the three evaluation cases). Those four pages were read from the PDF images. SL pages used only as cross-checks: `CapturingRaceFormula`, `NoEyeVersusNoEyeCapturingRace`, `EyeVersusNoEyeCapturingRace`, `ApproachMove`, `CGTValuesInSemeai`, `CountingLibertiesAndWinningCapturingRaces`, `GoResearchOnSemeai`.

### SemGo applies only to no shared liberties or simple shared liberties

- **Page:** Nakamura 2009, Abstract and §1, pp. 177–178; §6 p. 195
- **Claim:** The method analyses capturing races with **no shared liberty** or **only simple shared liberties**. It uses combinatorial game values of external liberties and an evaluation formula for the outcome. Complicated shared-liberty regions, and kos inside capturing races, are left open. Eyes, capturing races, and endgames still need a unified description.
- **Why checkable:** A race whose shared region is a single chain of dame is in scope. A branched shared region, or a ko inside the race, is outside the paper’s proved formula.
- **Notes:** SL `CapturingRaceFormula` likewise assumes only outside, eye, and shared liberties. Neither source covers ko-races; Hunter’s book Chapter 4 is the SL pointer for those.

### Capturing-race terminology: essential, safe, neutral, regions, four liberty kinds

- **Page:** Nakamura 2009, §2 Terminology, pp. 178–179, Figure 1
- **Claim:** A **block** is a maximal connected same-colour set; its adjacent empties are liberties. An **essential block** must be saved; capturing it decides the race. A **safe block** is alive or assumed safe. A **neutral block** is neither; saving or capturing it does not decide the race. A **liberty region** is surrounded by at least one essential block plus other essential and safe blocks, and contains only empties and neutral blocks. It is **external** if its boundary is not essential blocks of both colours, and an **eye region** if its boundary is entirely essential blocks of one colour. **External liberty** = liberty in an external region. **Shared liberty** = common liberty of a Black essential block and a White essential block. **Plain liberty** = liberty also adjacent to an opponent’s safe block; it can be filled with no extra approach move. **Eye liberty** = liberty in an eye region. In an external region the owner of the essential block is the **defender** and the opponent is the **attacker**.
- **Why checkable:** Figure 1 labels one external liberty, one shared liberty, one eye liberty, and the essential blocks. Classify each empty on that diagram.
- **Notes:** This attacker/defender split is local to an external region. In a shared region the paper later notes a player can be attacker and defender at once.

### Eye-liberty count is at least the number of eye liberties

- **Page:** Nakamura 2009, §2, p. 179, citing Müller [8]
- **Claim:** The liberty count of an eye region is **greater than or equal to** the number of eye liberties. Eye liberties behave like external liberties in capturing races.
- **Why checkable:** A 4-space eye has 4 empty points and 5 liberties in the centre table already folded in Batch 1 (`4=5`). The inequality holds; equality holds for a 1-point eye.
- **Notes:** Matches SL big-eye liberties. The paper does not restate the 1,2,3,5,8,12,17 table.

### Müller’s nine classes; Formula 1 decides class 0 and class 1

- **Page:** Nakamura 2009, §2 Related research, pp. 179–180, Figure 2 and Formula 1
- **Claim:** Müller classifies semeai into **nine classes** by external/shared liberty type and eye status. Formula 1 evaluates **class 0 and class 1**: exactly one essential block of each colour, only plain external and shared liberties, and either no eye or one eye in nakade shape. `Δ` = attacker’s advantage in external liberties. `S` = shared liberties. `F = S` if `S = 0` or the defender has an eye; `F = S − 1` if `S > 0` and the defender has no eye. The attacker can win if **`Δ ≥ F`**.
- **Why checkable:** Figure 2 shows class 0–3 examples. Plug SL diagram [5]: no eyes, `S = 2`, `F = 1`, `Δ = 0`, so `0 ≥ 1` fails and the attacker cannot win. Plug [7]: `Δ = 2`, `F = 1`, attacker can win.
- **Notes:** SL `CapturingRaceFormula` states the same `Δ ≥ F` and the same `F`, including `F = S = 0` when there are no shared liberties. SL `GoResearchOnSemeai` also records Müller’s nine classes. Findings Batch 1 already listed the formula; the paper is the source that attributes it to Müller and restricts it to plain liberties.

### Formula 1 needs every liberty count to be a number

- **Page:** Nakamura 2009, p. 180
- **Claim:** Formula 1 is enough for one-eye-versus-no-eye and big-eye-versus-small-eye races **when all liberties are plain**, so every liberty count is a number. In higher classes, liberty counts are **games** whose values change with each move.
- **Why checkable:** Figure 3(b) is `{3|0}`, not the integer 3. A race whose external region has that switch cannot be decided by plugging physical dame counts into `Δ ≥ F`.
- **Notes:** SL approach-move examples are the same gap: physical dame undercount.

### SemGo scores the opponent’s moves needed to remove every liberty

- **Page:** Nakamura 2009, §3, pp. 180–181
- **Claim:** SemGo has the same rules as Go except scoring. The terminal score is the number of liberties of essential blocks, and **exactly** the number of the opponent’s moves required to take away all those liberties. Black is Left and scores positive; White is Right and scores negative. Unlike eyespace values, no liberty is secure: the attacker can fill liberties one by one, including liberties inside an eye. Endgame CGT can avoid an explicit terminal score by forbidding pass and allowing a prisoner-return; SemGo cannot.
- **Why checkable:** A group with 3 plain liberties has SemGo score 3 if Black owns it and White must spend 3 fills, or −3 with colours reversed. An approach liberty that needs a protecting play scores more than 1.
- **Notes:** This is the same quantity Hunter later calls a liberty after redefining it as “moves to capture,” and that SL `ApproachMove` counts by including approach plays.

### External liberty score is at least the physical liberty count

- **Page:** Nakamura 2009, §3 Figure 3, p. 181
- **Claim:** In general, liberty scores in external liberty regions are **≥** the number of liberties of the essential blocks. Figure 3(a): White has three liberties, but Black cannot fill one immediately — the fill would put Black in atari, White captures five Black stones, and White lives. Black must first protect the false eye. The position’s SemGo value is **−4**. Figure 3(b): White first → score 0; Black first → 3 liberties; value **`{3|0}`**. Figure 3(c): Black first can connect two stones and reach 4; value **`{4|0}`**.
- **Why checkable:** Play Figure 3(a) and count that capture needs 4 Black moves, not 3. Play 3(b) both ways and confirm 0 vs 3. Play 3(c) Black-first and confirm 4.
- **Notes:** SL findings already noted “liberty score ≥ physical dame.” The paper’s Figure 3 is the checkable instance, including the −4 rather than −3 count.

### Defender moves that do not gain a liberty are pruned

- **Page:** Nakamura 2009, §3, pp. 181–183, Figures 4–6 and the terminal-score sidebar
- **Claim:** The attacker always has a useful fill. The defender should stop if he cannot extend his own liberties by at least one; reducing his own liberties is always bad. Terminal-score process: (i) play out all legal moves until the essential block has no liberty; leaf nodes are 0; once liberties become plain, count them. (ii) Bottom to top: if a node’s temperature is **≤ 1**, prune the defender’s branch. If the node becomes `{ | n}`, replace it by **`n+1`**; if `{−n | }`, replace it by **`−n−1`**. This replacement is **exactly contrary to conventional CGT**. Figure 4: one simple dame is `{0|0} = *`; with Black’s essential block the Black option is pruned and the value becomes **1**; with White’s essential block the value becomes **−1**. Figure 5: three one-liberty positions, including a Black threat to gain liberties, all score **1** after pruning. Figure 6: the threat against White in Figure 3(a) is reversed by Black’s fill, White’s option is pruned, and the tree ends at −4 / −3 / −2 / −2 / −BIG.
- **Why checkable:** On Figure 4(b), refuse Black’s self-fill and confirm the remaining White fill leaves Black with 0 liberties, score 1. Confirm `{ | 0}` becomes 1, not 0.
- **Notes:** Conventional CGT would treat `{ | n}` as a Left skip toward n, not as n+1. A SemGo evaluator that uses ordinary stopping values will mis-score one-liberty terminals.

### SemGo is won by filling every opposing essential liberty, not by the last move

- **Page:** Nakamura 2009, §3 Evaluation method, pp. 183–184
- **Claim:** The winner is the player who fills all liberties of all of the opponent’s essential blocks in all summands. Suicidal moves are forbidden **except for the last winning move**. Endgames and eyespaces are last-move / infinitesimal contests; SemGo is not.
- **Why checkable:** After the last liberty of an essential block is filled, the capturing stone may occupy a point that would otherwise be suicide. That last fill is legal in SemGo and decides the race.
- **Notes:** Same last-shared-liberty capture order already recorded in `HANDOFF.md` for the SL [5] trust gate. The paper states the SemGo rule; it does not analyse seki.

### Smallest SemGo incentive is 1-ish, so the operator is cooling by 2

- **Page:** Nakamura 2009, pp. 183–184
- **Claim:** In endgames and eyespaces the smallest incentive is infinitesimal (0-ish), and cooling by 1 (chilling) is the main operator. In SemGo the smallest incentive is **1-ish**, because the attacker can always fill one liberty. Cooling by 1 makes SemGo 0-ish; a second cooling by 1 yields the winner. **Cooling by 2** is the analysis operator. Evaluation assumes each summand is an external liberty region and no shared region exists. Let `g = Cool(G, 2)`.
  - Case 1: `g` integer. `g > 0` Black wins; `g < 0` White wins; `g = 0` first player wins.
  - Case 2: `n < g < n+1`. Black first rounds `g` up to `n+1` and keeps the move; White first rounds `g` down to `n` and keeps the move. Then apply Case 1.
  - Case 3: `g` incomparable with integer `n`. Black first rounds up to `n+1`; White first rounds down to **`n−1`**. Then apply Case 1.
  The rounded value is the **adjustment value**.
- **Why checkable:** `{4|0}` cooled by 2 is `{2|2} = 2*`, not 2. Case 3 White-first drop to `n−1` is the extra liberty of incomparability; Case 2 White-first only drops to `n`.
- **Notes:** Batch 3 already distinguished Nakamura cooling-by-2 from endgame chilling. The three cases and the Case 2 / Case 3 split were not previously written down from the paper.

### Partial-board Problems 1–4: cooled totals and unique winning moves

- **Page:** Nakamura 2009, §4.1, pp. 185–188, Figures 7–11
- **Claim:** Problems 1–3 share Black’s upper essential block, split into three subgames. Upper left `{4|0}` cools by 2 to **`2*`**. Upper right `{6|{4|0}}` cools by 2 to **`4↑`**.
  - Problem 1: lower part cools to **−7**. Total `2* + 4↑ + (−7) = −1↑*`. Adjustment value **0**. Black first can win. Only winning move: play to `*`. Playing to `↑` gives White tedomari and White wins.
  - Problem 2: lower `{−5|−9}` cools to **`−7*`**. Total `2* + 4↑ − 7* = −1↑`. Black rounds up to 0 and wins. Only winning move: play to `↑`. Success: `a` and `b` are miai. Failure: `a` and `c` are miai and White gets tedomari.
  - Problem 3: lower `{−5|−8}` cools to **`−6½`**. Total `2* + 4↑ − 6½ = −½↑*`. Since `0 > −½↑* > −1`, adjustment value 0 and Black first wins. Two winning moves: `↑` and `*`.
  - Problem 4: upper `{−5|−8}` cools to `−6½`; lower left `{{{8|5}|3}|1}` cools to **`2⅞`**; lower right `{{6|3}|1}` cools to **`2¾`**. Total `−6½ + 2⅞ + 2¾ = −⅞`. Adjustment value 0. All subgames are numbers, so Black’s winning move is in the subgame with the **largest denominator**.
- **Why checkable:** Recompute each cooled sum. On Problem 1 play both first moves and confirm only the `*` play leaves Black tedomari. On Problem 4 compare denominators 2, 8, 4 and play the ⅞ subgame.
- **Notes:** The repo text extract garbles the signs and stars (`1↑` instead of `−1↑*`). The PDF figures are the checkable source. Integer-part markings on Figure 9 follow *Mathematical Go*.

### Whole-board Problems 5 and 6

- **Page:** Nakamura 2009, §4.2, pp. 188–192, Figures 12–16
- **Claim:** Problem 5 splits into six non-integer subgames. Cooled values from Figure 14: A `2*`, B `−2*`, C `3*`, D `2↓`, E `−4`, F `6↑*`. Total **`−1↑`**, because Black has two more liberties and White ten more outside those six. Since `0 > −1↑ > −1`, Black first rounds up to 0 and wins. Recommended move attacks one marked point; attacking the other marked point also wins. The fight ends at Black 11, but **49 moves** are required until the essential block is captured. Playing the starred failure point loses even if Black later takes both recommended points.
  Problem 6 splits into thirteen subgames. Figure 16(b):
  | Subgame | Value | Atomic weight |
  | --- | --- | ---: |
  | A | `1¾` | 0 |
  | B | `2{−3\|0³}` | −3 |
  | C | `3{−1\|0}` | −1 |
  | D | `3↑*` | 1 |
  | E | `1¾` | 0 |
  | F | 3 | 0 |
  | G | −1 | 0 |
  | H | `−2½` | 0 |
  | I | `−4↓` | −1 |
  | J | `−2*` | 0 |
  | K | −1 | 0 |
  | L | `−3{0\|+2}` | 1 |
  | M | `−2{0²\|+3}` | 2 |
  | Total | **−1-ish** | **−1** |
  Total is fuzzy with −1. Black’s adjustment value is 0, so Black can win. **Only** winning move: subgame C. After Black 27, Black has **22** liberties and White **21**, so Black wins whoever moves next. Subgame D’s tree is `{{7|3}, 5 | 1}`, which cools by 2 to `3{0,* | 0} = 3↑*`.
- **Why checkable:** Add the thirteen Problem 6 atomic weights and confirm −1. Play Problem 6 first move in C versus any other subgame. After the published 27-move sequence, count 22 vs 21.
- **Notes:** Problem 5 Figure 13(b) marks the two winning attacks; the paper does not print a numeric table for those six values beyond Figure 14’s trees.

### SemGo corridors: width 3 matches endgame width 1; width 1 or 2 are integers

- **Page:** Nakamura 2009, §5, pp. 191–194, Figures 17–20
- **Claim:** In SemGo, width-three corridors correspond exactly to width-one corridors in endgames. Width-one and width-two corridors have **integer** values. Figure 18 tree: 0, 2, 4, …, then `2n+x` and `2n`. Figure 17(a) corridors: top `n=3, x=8`; middle `n=4, x=5`; bottom `n=5, x=4`. Cooled values in Figure 17(b): top **`4|0²`**, middle **`10³`**, bottom **`5`**. Therefore move **`b > a > c`**. Difference game Figure 19: right side mirrors left, Black’s essential block has one extra top-centre liberty, and White has just played the point corresponding to `b`. Black wins by playing `b` and mirroring, assuming an essential block cannot make two eyes without capturing the opponent. Black first at `a` gives White tedomari and Black loses; every continuation after `a` still loses the difference game.
- **Why checkable:** Compare the three cooled values and play `b` vs `a` on Figure 19. Confirm width-1 / width-2 catalog entries below are integers (`1`, `2`, `5`, `10`).
- **Notes:** Batch 3 corridor series `*`, `↑`, `↑↑*`, … are **endgame chills**. They are not SemGo corridor values. Do not substitute one catalog for the other.

### Figure 20 SemGo corridor catalog

- **Page:** Nakamura 2009, Figure 20, p. 194
- **Claim:** Printed SemGo corridor values, in catalog order:
  - dyadic fractions `1/2`, `1/4`, `1/8`, `1/16`, `1/32`, `1/64`
  - infinitesimals `*`, `↓`, `↓*`, `↓↓`, `↓↓*`
  - `5*`, then integers `1` and `10`
  - switches `0²`, `0³`, `0⁴`, then integer `2`
  - `2|0`, `2|0²`, integer `2`, switch `3|0`
- **Why checkable:** Read each labelled diagram. Width-1 and width-2 entries are the integers; width-3 entries carry the fractions, stars, downs, and switches.
- **Notes:** Some catalog glyphs are small; the values above are the ones legible on the 2009 PDF page. A later reader should re-check any glyph that looks like `0²` versus `0↑` against the printed figure before encoding it.

### Formula 2 replaces Δ by the cooled adjustment value

- **Page:** Nakamura 2009, §6 Formula 2, p. 195
- **Claim:** `G` = entire semeai game excluding shared-liberty regions. `Δ'` = adjustment value of `Cool(G, 2)` for the attacker. `S` = shared liberties. `F = S` if `S = 0` or the defender has an eye; `F = S − 1` if `S > 0` and the defender has no eye. The attacker can win if **`Δ' ≥ F`**. Formula 2 is Formula 1 with the sum of external liberty regions replaced by that adjustment value, so it covers higher classes whose liberty counts are games. Simple shared liberties are included; the worked examples in §4 assume no shared region.
- **Why checkable:** On a plain-liberty race, `Cool(G, 2)` is an integer and `Δ'` equals ordinary `Δ`, so Formula 2 reduces to Formula 1. On Problem 1, `Δ'` is the adjustment value 0 of total `−1↑*`.
- **Notes:** SL `CapturingRaceFormula` is Formula 1, not Formula 2. Findings that say “Nakamura cooling by 2” without `Δ'` and `F` are naming the operator, not the win test.

### Cross-check: SL capturing-race formula matches Formula 1, including the seki gap

- **Page:** Nakamura Formula 1 p. 180 and Formula 2 p. 195; SL `CapturingRaceFormula`; SL `NoEyeVersusNoEyeCapturingRace`
- **Claim:** SL and Nakamura agree on `Δ ≥ F` and on `F = S` / `S−1`. SL adds three clauses the paper does not state: (1) `Δ = F` is unsettled, attacker must move; (2) if the attacker fails, the outcome is seki or death; (3) seki needs equal eye status and enough shared liberties — **two** if eyeless, **one** if both have eyes. Nakamura’s formulas are attacker-win tests. They do not decide seki versus death when `Δ < F`.
- **Why checkable:** SL [5]: `Δ = 0 < F = 1`, Formula 1 says the attacker cannot win. SL then concludes seki because both sides fail and `S = 2`. The paper never mentions seki. SL [6]: `Δ = 1 = F`, SL says sente decides; Formula 1’s `≥` treats equality as attacker-can-win, which matches “attacker wins if he moves,” not a seki verdict.
- **Notes:** The exact-math trust gate evaluates [5]/[6]/[7] by liberty-game search with pass, which is the right tool for the seki clause Nakamura leaves out.

### Cross-check: approach-move and Hunter “moves to capture” match SemGo, not physical dame

- **Page:** Nakamura pp. 179–181; SL `ApproachMove`; SL `CountingLibertiesAndWinningCapturingRaces`; SL `NoEyeVersusNoEyeCapturingRace` Example 3
- **Claim:** SL counts an approach move as an extra outside liberty. Nakamura’s plain liberty is exactly a liberty fillable with no approach move, and Figure 3(a) shows a 3-liberty group whose capture cost is 4. Hunter, after approach moves, redefines a liberty as moves-to-capture and calls adjacent empties physical liberties. SemGo’s terminal score is that same moves-to-capture count.
- **Why checkable:** SL Example 3: White’s approach `c` counts as a liberty, White wins even if Black has sente. Nakamura Figure 3(a): 3 physical liberties, score −4.
- **Notes:** Findings already said Δ and SemGo aim at this quantity. The paper confirms the identification and supplies the ≥ inequality.

### Cross-check: Spight’s ↑ construction is not Nakamura’s terminal rule

- **Page:** SL `CGTValuesInSemeai`; Nakamura pp. 182–184
- **Claim:** Spight stops play at capture, zeros the terminal scores, and obtains `↑` with atomic weight 1, as a model of one approach move. He states there is no single translation from approach-move count to atomic weight once life, connection, seki, or leftover small plays matter. Nakamura keeps liberty-count terminals, prunes defender moves, and replaces `{ | n}` by `n+1`, contrary to conventional CGT. Problem 6 uses atomic weights, but the win test is still cooling-by-2 plus adjustment, not “atomic weight ≥ 1.”
- **Why checkable:** Apply Spight’s zero-terminal tree and Nakamura’s `{ | 0} → 1` replacement to the same one-liberty position; the values differ (`↑` versus `1`).
- **Notes:** Findings Batch 1 recorded Spight’s `↑` claim and said it complements cooling-by-2. The paper shows they are different games: Spight models approach-move intuition; Nakamura scores remaining capture cost.

### Cross-check: Hunter’s six types and Müller’s nine classes are different partitions

- **Page:** Nakamura p. 179; SL `CountingLibertiesAndWinningCapturingRaces`; SL `GoResearchOnSemeai`
- **Claim:** Hunter partitions races into six types by eye status and inside-liberty count (no-eye ≤1 inside; no-eye ≥2 inside; one eye vs none; same-size big eyes; big vs smaller; small vs small). Müller, as cited by Nakamura, partitions into nine classes by external/shared liberty type and eye status. Formula 1 covers Müller class 0 and 1 only. The paper never mentions Hunter’s types, big-versus-small seki impossibility, or the SL eye-versus-eye comparison tables.
- **Why checkable:** A plain no-eye race with `S = 2` is Hunter type 2 and Müller class 0/1. A race whose external liberties include a `{3|0}` switch is a higher Müller class even if Hunter still labels it type 2.
- **Notes:** Exact-math Hunter classifiers can stay on SL/Hunter. Nakamura is the upgrade path when liberty counts are games.

### Cross-check: claims the paper does not support

- **Page:** Nakamura 2009, entire paper, compared with `GROK_SL_FINDINGS.md` capturing-race entries
- **Claim:** The paper does **not** state or prove: seki as mutual zugzwang; SL diagrams [5]/[6]/[7] as seki / unsettled / clean win; eye-versus-eye small/small, big/small, or same-size-big comparisons; “seki impossible” for eye-versus-no-eye or big-versus-small; fill outside liberties first; two first-line hanes gain a liberty; shared dame goes to the bigger eye; eyes can lose a race by removing a liberty; double shortage; race-to-capture-in-the-corner counts; Jasiek fighting-liberty numbers. Those remain SL / Hunter / Müller claims. Findings item 2 says “Jasiek gaps documented” on `CapturingRaceFormula`; that SL page does not mention Jasiek. Jasiek’s fighting-liberty objection is on the Hunter book discussion page.
- **Why checkable:** Search the 20 PDF pages for seki, Hunter, Jasiek, hane, and “fill outside.” None of those decision rules appear. Search `CapturingRaceFormula` HTML for Jasiek: no hit.
- **Notes:** Do not cite Nakamura as authority for the seki trust gate or for Hunter type 4–6 comparisons.

### Repo Nakamura extract is incomplete for the CGT core

- **Page:** `docs/sources/nakamura-counting-liberties-capturing-races.txt` versus PDF pp. 181–184
- **Claim:** The checked-in extract jumps from Figure 3’s prose into Case 1 of the evaluation method. Missing from that text layer: Figure 3 values `−4`, `{3|0}`, `{4|0}`; pruning; Figure 4 values `*`, `1`, `−1`; the reverse-CGT replacement `{ | n} → n+1`; Figures 5–6; the 1-ish incentive; cooling by 2; Cases 2 and 3; the definition of adjustment value. Later extract lines also drop signs and stars on Problems 1–3 (`1↑*` for `−1↑*`).
- **Why checkable:** `rg` the extract for `cooling by 2`, `adjustment value`, `{3 | 0}`, and `prune`. The cooling phrase appears only in the Problem 1 sentence, not in §3. The PDF pages 181–184 contain the missing boxes.
- **Notes:** Findings item 4 (“paper extract already in `docs/sources/`”) is true as a citation and false as a complete read. Batch 5 is the page-by-page read.

## High-value pages still not fully folded after Batch 5

Batch 4 closed the Round 2 remainder. Batch 5 closed the Nakamura paper. Still available if a later worker continues SL rather than papers: `MiaiValuesList/Discussion` game trees beyond the corrections cited in Batch 4, `UnderTheStonesProblem1`–`11` solution subpages, `DoInferiorPlaysHaveValues`, and remaining `?` table cells (`126WN`, `223WN`, `511WW`, `511WN`). Müller’s own *Race to capture* paper is cited by Nakamura and by SL `GoResearchOnSemeai` but is not in `docs/sources/`.

## Batch 5 sweep stats

- Nakamura PDF pages read: 20 (book pp. 177–196), including Figures 1–20
- Repo extract lines: 358; PDF text-layer lines after `pdftotext -layout`: 880
- Book pages absent from the repo extract’s CGT core: 181–184
- SL capturing-race pages re-read for cross-check: 7
- Formula 1 / Formula 2 agreement with SL `Δ ≥ F`: yes on the win test; no on the seki clause
)

## Batch 6 — Nakamura book pp. 181–184 recovered; remaining thin SL pages folded

Worker J’s Batch 5 already read Nakamura’s PDF, but the standing task for this pass is an independent recovery of book pp. 181–184 and a fold of the Batch 5 remainder list. The PDF `/tmp/nakamura_paper/23nakamura.pdf` (20 pages, book pp. 177–196) was re-read for book pp. 181–184 (PDF pages 5–8) from `pdftotext -layout` and 200 dpi page renders. The remainder items were then read in the SL dump: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, the `?` cells on `TableOfNotchers` / `CriticalNotchers`, and `UnderTheStonesProblem1`–`11` with their solution subpages. Müller’s *Race to capture* (GPW ’99) was fetched from the Internet Archive because the Alberta URL now returns 404. Batches 1–5 above are unchanged.

### Independent recovery of Nakamura book pp. 181–184

- **Page:** Nakamura 2009, book pp. 181–184 = PDF pp. 5–8 of `/tmp/nakamura_paper/23nakamura.pdf`
- **Claim:** The PDF contains the four book pages the repo extract dropped. Book p. 181 starts with the running header `COUNTING LIBERTIES IN GO CAPTURING RACES 181` and, after Figure 3, continues: “In order to obtain CGT expressions, we have to prune the useless moves explicitly in contrast to endgames and eyespace values.”
- **Why checkable:** Confirm the PDF has 20 pages. `pdftotext -f 5 -l 5 -layout` starts with that header and contains the pruning sentence. The repo extract still jumps from the Figure 3(a)–(c) paragraph into the garbled Case 1 fragment `0, Black wins. If g < 0, White wins.`
- **Notes:** Worker J’s Batch 5 already recorded the missing CGT core. This batch re-reads the same four pages from the page renders and records the diagram-level values that the extract cannot show.

### Figure 3 diagrams: −4, {3 | 0}, and {4 | 0}

- **Page:** Nakamura 2009, book p. 181, Figure 3(a)–(c)
- **Claim:** Figure 3(a) is labelled **−4**. White’s essential block has three liberties; Black cannot fill White’s external liberty immediately, because that play puts Black’s attacking block in atari, White captures Black’s five stones, and White lives. Black must first protect the false-eye point. External-liberty scores are therefore ≥ the number of liberties of the essential block. Figure 3(b) is labelled **`{3 | 0}`**: White first → score 0; Black first → 3 liberties. Figure 3(c) is labelled **`{4 | 0}`**: Black first can connect two stones and the score becomes 4.
- **Why checkable:** On the p. 181 render, read the three captions under Figure 3. Play 3(a) and count that capture needs 4 Black moves, not 3.
- **Notes:** The Figure 3 prose is already in the repo extract. The three diagram labels are only on the PDF page.

### Figure 4: one dame is `*`; Black’s one-liberty block prunes to 1; White’s to −1

- **Page:** Nakamura 2009, book pp. 181–182, Figure 4(a)–(e)
- **Claim:** Figure 4(a) has exactly one dame; the ordinary CGT value is `{0 | 0} = *`. Figure 4(b) is Black’s essential block with one liberty; Black’s option of reducing his own liberty is pruned. Figure 4(c), labelled “Ditto, pruned,” assigns **1** to the root. Figure 4(d)/(e) is White’s essential block; the pruned value is **−1**.
- **Why checkable:** On the p. 182 render, confirm the five captions and the three root values `*`, `1`, and `−1`.
- **Notes:** This is the printed instance of the reverse-CGT terminal rule. Batch 5 already recorded the same replacements from these pages.

### Terminal-score sidebar: leaves are 0; temperature ≤ 1 prunes the defender

- **Page:** Nakamura 2009, book p. 182, boxed “Process for Assigning Terminal Score”
- **Claim:** (i) Play out all legal moves for both players until the essential block has no liberty. At present it does not matter whether the move is good or bad. **All the leaf nodes are zero.** In practice, count the number of liberties when they become plain liberties. (ii) From bottom to top: if the temperature of a node is **less than or equal to one**, prune the defender’s branch. If the resulting node is `{ | n}`, replace it by **`n+1`**; if `{-n | }`, replace it by **`-n-1`**. This replacement is **exactly contrary to conventional CGT**.
- **Why checkable:** On the p. 182 render, read the two numbered steps and the two replacement arrows. Confirm the leaves are 0, not the later terminal integers.
- **Notes:** The integers appear only after the bottom-to-top prune/replace pass. The first step leaves every leaf at 0.

### Figure 5: three one-liberty positions all score 1

- **Page:** Nakamura 2009, book p. 183, Figure 5
- **Claim:** A number in parentheses is the temperature of the node. All three positions in Figure 5 have the same score of **1**, even if Black poses a threat to gain liberties at the bottom position. Top row: board with one Black stone and one liberty; unpruned tree `0(0)` with children 0 and 0; pruned value 1. Middle row: Black stone with a second-line neighbour; unpruned root `0(0)` whose left child is another `0(0)` with children 0 and 0; pruned value 1. Bottom row: two Black stones; unpruned root `0(0)` whose left child is `2(2)` with children **4** and **0**; pruned value 1.
- **Why checkable:** On the p. 183 render, confirm the three pruned roots are all 1, and that only the bottom unpruned tree contains `2(2)` with children 4 and 0.
- **Notes:** Figure 5 is on p. 183, not p. 182. The `2(2)` node is a child that pruning discards, after which the root is still 1.

### Figure 6 is on p. 184: three −2 leaves plus −BIG

- **Page:** Nakamura 2009, book p. 184, Figure 6, “The game tree of Figure 3(a).”
- **Claim:** The root is **−4**. Black’s left branch is **−3** and ends at one **−2** board. White’s right branch is pruned (dotted) and the remaining leaves are **−2**, **−2**, and **−BIG**. The leaf multiset is therefore `−2, −2, −2, −BIG`. Batch 5 recorded the tree as ending at `−4 / −3 / −2 / −2 / −BIG`, which lists two −2 leaves. The page render shows three.
- **Why checkable:** Open the p. 184 render and count the −2 captions under Figure 6. Confirm there are three, not two. Confirm Figure 6 is on p. 184, not p. 183.
- **Notes:** −4 and −3 are internal node values, not leaves. This is a findings correction only.

### SemGo winner, 1-ish incentive, and cooling by 2

- **Page:** Nakamura 2009, book pp. 183–184, “Evaluation method”
- **Claim:** The winner is the player who fills all the liberties of all of the opponent’s essential blocks in all summands. Suicidal moves are forbidden except for the last winning move. In endgames and eyespaces the smallest incentive is 0-ish and cooling by 1 (chilling) is the main tool. In SemGo the smallest incentive is **1-ish**, because the attacker always has a move to fill the opponent’s liberties one by one. Cooling by 1 makes SemGo 0-ish; another cooling by 1 gives the winner. Cooling by 2 is the most important technique for SemGo. The evaluation procedure assumes each summand is an external liberty region and that no shared liberty region exists. The value rounded up and down in Cases 2 and 3 is called the **adjustment value**.
- **Why checkable:** The 1-ish sentence is the last line of p. 183. The cooling-by-2 sentence and the adjustment-value definition are the first paragraphs of p. 184, under Figure 6.
- **Notes:** Batch 5 already stated the 1-ish / cooling-by-2 result. The page split matters because the repo extract drops both halves.

### Evaluation Cases 1–3 on book p. 184

- **Page:** Nakamura 2009, book p. 184, boxed “Evaluation Method of SemGo”
- **Claim:** Let `G` be SemGo and `g` the game of `G` cooled by 2. Case 1, `g` an integer: `g > 0` Black wins; `g < 0` White wins; `g = 0` the first player wins. Case 2, `n < g < n+1` for integer `n`: Black first rounds `g` up to `n+1` and keeps the turn; White first rounds `g` down to `n` and keeps the turn; then apply Case 1. Case 3, `g <> n` (`g` not comparable to integer `n`): Black first rounds up to `n+1`; White first rounds down to **`n−1`**; then apply Case 1.
- **Why checkable:** On the p. 184 render, confirm Case 3 White-first rounds down to `n − 1`. Both the repo extract and `pdftotext` of the PDF write that fragment as `n 1`, with the minus sign lost in the text layer.
- **Notes:** Book p. 195 Formula 2 uses the attacker’s adjustment value of `Cool(G, 2)` instead of a simple liberty count. The printed `F` definition is unchanged.

### Repo extract still omits the CGT core of pp. 181–184

- **Page:** `docs/sources/nakamura-counting-liberties-capturing-races.txt` versus PDF pp. 5–8
- **Claim:** The checked-in extract still lacks the pruning sentence, Figure 4, the terminal-score sidebar, Figure 5, Figure 6, the 1-ish / cooling-by-2 argument, and a clean Cases 1–3 block. Later extract hits for `cooling by 2`, `1-ish`, `adjustment value`, and `prune` belong to the examples section and the conclusion, not to pp. 181–184.
- **Why checkable:** `rg -n 'temperature of a node|smallest incentive is 1-ish|Ditto, pruned|Process for Assigning' docs/sources/nakamura-counting-liberties-capturing-races.txt` returns no match. The same strings appear in `pdftotext -f 5 -l 8` of the PDF.
- **Notes:** Allowed files for this worker exclude `docs/sources/`, so the extract was not patched.

### MiaiValuesList/Discussion: button consistency, 6 / 7 / 6.5

- **Page:** [MiaiValuesList/Discussion](https://senseis.xmp.net/?MiaiValuesList%2FDiscussion), opening button thread
- **Claim:** Under area scoring a Japanese dame is worth 1; under territory scoring it is worth 0. Taking the button under area scoring is worth 0.5, so for consistency taking the button under territory scoring is worth **−0.5**. Worked example: Black plays the last dame, White takes the button, then two passes. Territory difference 6 in Black’s favour; area difference 7; after White takes the button the area difference before komi is **6.5**. If White loses 0.5 for taking the button under territory scoring, the territory difference before komi is also 6.5.
- **Why checkable:** Read Bill’s two replies in the `-0.5` section and confirm the 6 / 7 / 6.5 arithmetic.
- **Notes:** This is a scoring-convention check, not a hunter classification.

### Two-stone capture is 1.00 and ambiguous; three-stone capture is 1.92 gote

- **Page:** same discussion page, sections `1.00 or 0.92 ?` and `1.00`
- **Claim:** Bill: capturing two stones “is a 1 point move, and it is ambiguous.” Capturing three stones “is gote. Capturing 3 stones, even when leaving a stone in atari, is bigger than capturing that stone back.” Calvin asked that a first-line double-gote hane be added to the 1.00 list; Bill: “Oversight corrected.”
- **Why checkable:** The two-stone diagram is Black 1 capturing two White stones on the first line. The three-stone diagram is Black 1 capturing three White stones. Confirm Bill’s “ambiguous” and “gote” sentences.
- **Notes:** Karl later computed 1.04 for the two-stone capture; the list entry under discussion remains 1.00 / ambiguous.

### Capture that also removes a potential point: miai value −1, or 0-point sente

- **Page:** same discussion page, “Capture and take away potential point”
- **Claim:** After Black 1 captures, White `a` is a zero-point move if Black would otherwise connect. Bill: the marked points are miai, so the position can be given miai value **−1** (the same as a pair of dame), or treated as a **0 point sente for White**.
- **Why checkable:** Confirm both bookkeeping sentences. The diagrams show Black 1 capturing, White 1 atari, and the two miai pairs.
- **Notes:** Calvin had asked whether the position belonged in the 0.0 section.

### The 1.06 crawl tree: D = −0.5, C = −1.25, B = −2.125, A = −1.0625

- **Page:** same discussion page, section `1.06`
- **Claim:** A visitor proposed 1.125. Bill’s tree is A over 0 and B; B over C and −3; C over D and −2; D over 0 and −1. “D is worth −0.5. C is worth −1.25. B is worth −2.125. A is worth −1.0625, and so the player who moves from A gains 1.0625.” The later note says Black’s leftover move is a corridor crawl worth 0.75, not a half-point move.
- **Why checkable:** Recompute the four means from the printed leaves. Confirm A = −1.0625, which rounds to the 1.06 list entry.
- **Notes:** The visitor’s 1.125 used a half-point leftover that Bill replaced with 0.75.

### The 1.92 three-stone tree: Andre 1 11/12, Karl 2 − 1/48, general n − 13/12 + 2^(−n−1)

- **Page:** same discussion page, section `1.92`
- **Claim:** Andre’s local counts are 1 11/12 and 3 5/6; “the 1 11/12 is not the 1 11/12 in this diagram, but the difference between the 1 11/12 and the 3 5/6,” which rounds to 1.92. Karl computed 1.98 = 2 − 1/48 for three stones and 1.04 for two stones. Karl’s general values: 1/3 for one stone (simple ko), 25/24 for two stones, 2 − 1/48 for three stones, and `(n − 13/12 + 2^(−n−1))` for `n ≥ 3`. Bill: the 5 case has no further move; the 2 case is a ko threat.
- **Why checkable:** Confirm Andre’s difference sentence, Karl’s 2 − 1/48, and the general formula. For `n = 3` the formula is `3 − 13/12 + 1/16 = 47/48 = 2 − 1/48`.
- **Notes:** The list heading 1.92 is Andre’s two-decimal rounding of 1 11/12. Karl’s unrounded value is 1.9791….

### Averaging and clipping: A = max(F, min(E, (D+E+F+G)/4))

- **Page:** same discussion page, Andre / Karl / Bill averaging thread
- **Claim:** Andre: in general the parent of `(A+B)/2` and `C` is `0.5 C + 0.25 (A+B)`, unless A is much larger than B, in which case the value is B (the lowest of the two). Bill’s four-leaf tree has D ≥ E ≥ F ≥ G and E ≥ A ≥ F. Karl restates the evaluation as `max(F, min(E, (D+E+F+G)/4))`. Bill: “Right, Karl,” subject to the restraints.
- **Why checkable:** Confirm both displayed rules and Bill’s acceptance.
- **Notes:** The clip stops a single extreme leaf from dominating the mean.

### Count tree {1 | 0} versus chilled number {0 | 1}

- **Page:** same discussion page, “Half point” tree
- **Claim:** The regular count tree of the half-point position is `0.5` over `1` and `0`, written `{1 | 0}`. In chilled Go the same number is `{0 | 1}`. Bill: `{1 | 0}` and `{0 | 1}` are two different games. The second is the number 0.5. The first has mean 0.5 but is not a number. Trees follow Black = Left, White = Right.
- **Why checkable:** Confirm both tree writings and Bill’s “two different games” sentence.
- **Notes:** Mixing the count tree with the chilled tree is the error this section is correcting.

### A 2/3-point sente: followers 2 19/24, 1 5/12, 1 1/6; reply while ambient temperature < 1 1/6

- **Page:** same discussion page, “Gains 5/12 ?” / “Sente”
- **Claim:** Robert first valued the play at 5/12. Bill: it is a **2/3 point sente**. Printed follower values: W1 = 2/3, B2 = 2 19/24, W3 = 1 5/12, B4 = 1 1/6. W3 is not sente; B4 only has to be hotter than W1. As long as White starts at an ambient temperature **less than 1 1/6**, Black should reply. Between that temperature and 2/3, White has the privilege of playing with sente in the original position. Final local temperature is 1/3.
- **Why checkable:** Confirm the four follower values and the 1 1/6 threshold. The sente diagrams show White 1 / Black 2, then Black 4 / White 3.
- **Notes:** Robert’s later trees recover 2/3 by cutting the branches whose temperature rises.

### Bill’s pruning method: erase inconsistent means from the top, then rebuild upward

- **Page:** same discussion page, worked tree after Robert’s top-down cuts
- **Claim:** Bill starts from a gote-filled tree whose root is 1.3125 (1.3125) over 2.625 (1.375) and 0. He erases inconsistent means and temperatures from the top downward, rebuilds a consistent subtree, and simplifies to root **1.5 (1.5)** over **3 (1)** and **0**, with leaves **4** and **2**. Top-down cutting can require a backtrack when temperature drops; Bill finds it easier to erase first.
- **Why checkable:** Follow the printed trees from 1.3125 (1.3125) to the simplified 1.5 (1.5) / 3 (1) / 0 / 4 / 2.
- **Notes:** Values percolate up from the leaves. A parent mean must stay between its grandchildren.

### Abe Dramatic Moments 3 − 1/12; temperature may rise until a stable follower

- **Page:** same discussion page, Robert Pauli / Bill on Abe p. 68
- **Claim:** Abe’s position is worth `2 + 11/12 = 3 − 1/12`. Robert’s naive tree shows temperature rising from 2/3 to 1. Method of multiples on eight copies, Black starting: `4×4 + 4×0 + 2×3 − 2×1 + 2 1/3 + 1 = 23 1/3 = 8 × (3 − 1/12)`. Bill: stop at a stable follower; the temperature rise is temporary. In sente it lasts until the final reply; in a reversal, until the final gote. A common reversal is the hanetsugi. Earlier on the same page Robert used `4 × 3 > 4 + 4 + 1 + 0` to check a sente follow-up.
- **Why checkable:** Confirm the `3 − 1/12` identification, the eight-copy sum, and the hanetsugi sentence. The diagrams show an enclosed White group with point `a`, then White 1 / Black 2 inside.
- **Notes:** The temporary rise is not a counter-example to chilling; the tree is cut at the stable follower.

### DoInferiorPlaysHaveValues: Bill assigns the crawl no miai value; monkey jump is 4.42

- **Page:** [DoInferiorPlaysHaveValues](https://senseis.xmp.net/?DoInferiorPlaysHaveValues)
- **Claim:** The second-line crawl was presented as a 3-point play. Bill: it is not correct play; the monkey jump is. Values assume correct play by both sides. “Miai value, no.” If the crawl’s miai value were 3, the preventing play would also be 3, but the monkey jump is **4.42**. Charles attributed 3.71 to the crawl. Bill: “I do not attribute any miai value to the crawl.”
- **Why checkable:** Confirm the 4.42 monkey-jump value and Bill’s refusal to assign the crawl a miai value.
- **Notes:** The page opens by saying an inferior gote is worth whatever it gains. The worked crawl is later treated as a losing sente, not as a list entry.

### Losing sente: 3-point or 1.42-point; comparison s <?> 2.92; tenuki is better still

- **Page:** same page, “Losing sente”
- **Claim:** After the crawl exchange Black has lost 1.42 on average: the crawl gained 3, the monkey jump would have taken 4.42. Bill first calls it a 3-point losing sente, then wonders whether it should be measured as a 1.42-point losing sente. Comparison using the value of sente `s`: `s − 1.42 <?> 4.42 − s`, which reduces to **`s <?> 2.92`**. The losing sente is better when `s > 2.92`. Tenuki is even better, gaining 2.92. Tenuki versus monkey jump: `s <?> 4.42 − s`, which reduces to **`s <?> 2.21`**. Compare the value of sente with half the miai value of a play.
- **Why checkable:** Confirm both reductions and the tenuki sentence.
- **Notes:** A losing sente can still be correct on a whole board. The page does not give the crawl a context-free miai value.

### TableOfNotchers `?` cells: 125WN is underlined L; 215WW is underlined LD; 511WW `?LD`; 511WN `?L`

- **Page:** [TableOfNotchers](https://senseis.xmp.net/?TableOfNotchers), [CriticalNotchers](https://senseis.xmp.net/?CriticalNotchers)
- **Claim:** The Batch 5 remainder named `126WN`. The 1abWN table, row 2 column 5, is `<u>L</u>` plus a `?` span. That cell is **125WN**. The page prose says the old chart gave 125WN as LK and the current chart gives L. The dump’s `?` span has no surviving href. The 2abWW table, row 1 column 5, is underlined **LD** plus `?`; that cell is **215WW**. The later preformatted list prints `215WW LD` with no `?`. The 511 block prints `<u>511WW</u>? LD` and `<u>511WN</u>? L`. 223WN is `L` in the 222WN–223WN pre list, with no `?`.
- **Why checkable:** In `tableofnotchers.html`, confirm 1abWN row 2 column 5, 2abWW row 1 column 5, the 511 pre block, and `223WN L`.
- **Notes:** 126WN is not a queried cell. CriticalNotchers’ White-sente list still prints `125WN K`, which disagrees with the table’s L.

### CriticalNotchers still heads 223WN with `?` / Alive; the White-sente list already says 223WN L

- **Page:** [CriticalNotchers](https://senseis.xmp.net/?CriticalNotchers)
- **Claim:** The critical two-space list prints `<u>223WN notcher</u>?: Alive. Anything weaker is unsettled.` The White-sente critical list later prints `223WN L` with no `?`. TableOfNotchers also prints `223WN L`. The remaining `?` on 223WN is therefore a heading annotation, not a table status.
- **Why checkable:** Compare the 223WN heading, the White-sente list, and the table cell.
- **Notes:** The same page still lists `125WN K` under White sente, against the table’s L.

### Under the Stones Problem 1: Black to kill; first-line sequence, then the inside play

- **Page:** [UnderTheStonesProblem1](https://senseis.xmp.net/?UnderTheStonesProblem1) and `/Solution`
- **Claim:** Problem 1 is Black to kill. JamesA’s solution diagram plays Black 1 on the first line, White 2, Black 3–6. Part 2 is Black 1 inside the White shape. The problem page itself prints only the starting diagram and a Solution link.
- **Why checkable:** Confirm the objective “Black to kill” and the two solution diagrams.
- **Notes:** The solution page does not print a Failure caption. The killing line is the numbered first-line sequence.

### Under the Stones Problem 2: Black to live; corner sequence; wrong point leaves no room for the throw-in

- **Page:** [UnderTheStonesProblem2](https://senseis.xmp.net/?UnderTheStonesProblem2) and `/Solution`
- **Claim:** Problem 2 is **Black to live**. JamesA’s first diagram is the corner sequence 1–8, with Black 1 on the first line and White 2 at the 1-1 point. Part 2 is Black 1 on the second line. A Failure diagram is printed. Dieter: Black 1 at the marked White stone is key to the under-the-stones tesuji; if Black plays the other point, Black has insufficient room for throwing in the recapturing stone.
- **Why checkable:** Confirm “Black to live”, the Failure diagram, and Dieter’s room-for-throw-in sentence.
- **Notes:** The printed failure is the wrong key point.

### Under the Stones Problem 3: Black to live; JamesA’s line fails; Dieter’s two points may be inverted

- **Page:** [UnderTheStonesProblem3](https://senseis.xmp.net/?UnderTheStonesProblem3) and `/Solution`
- **Claim:** Problem 3 is Black to live, from a Go Seigen book. JamesA’s “Does this work?” line is followed by a Failure diagram: “W2 puts Black on the spot,” with points `a` and `b` marked. Dieter’s Var 1 notes `W4` at the circled point and `B5` at the squared point. “The order of B1 and B3 can be inverted.”
- **Why checkable:** Confirm the Failure caption, the `a`/`b` failure diagram, and Dieter’s B1/B3 invertibility note.
- **Notes:** The objective is life.

### Under the Stones Problem 4: Black to play; the result is ko

- **Page:** [UnderTheStonesProblem4](https://senseis.xmp.net/?UnderTheStonesProblem4) and `/Solution`
- **Claim:** Problem 4 is Black to play. The solution opens “This is a ko.” After the ko-starting sequence, if a ko threat is answered, Black cannot kill by playing under the stones. Continuations 1 and 2 are printed. White is alive because of a second eye at `a`. Later diagrams cover a ko-threat reply and two reply variations; one variation makes `f` and `b` miai for White’s second eye.
- **Why checkable:** Confirm the Ko caption, both continuations, and the second-eye-at-`a` sentence.
- **Notes:** The printed result is a ko.

### Under the Stones Problem 5: Black to play; Gokyo Seimyo; 11 at a; a and b miai

- **Page:** [UnderTheStonesProblem5](https://senseis.xmp.net/?UnderTheStonesProblem5) and `/Solution`
- **Claim:** Problem 5 is Black to play and appeared in the Gokyo Seimyo. The solution prints Diagrams 1–5, with Diagram 1 labelled “11 at a”, then Error / ko, then two Life? diagrams. unkx80: Black can play the two named points; then `a` and `b` are miai.
- **Why checkable:** Confirm Diagram 1 runs through move 11 at `a`, and confirm the miai reply to the Life? question.
- **Notes:** The page does not name the shape “bulky five.” The printed captions are Solution / Error / ko / Life?.

### Under the Stones Problem 6: Black to play; result is ko, White taking first

- **Page:** [UnderTheStonesProblem6](https://senseis.xmp.net/?UnderTheStonesProblem6) and `/Solution`
- **Claim:** Problem 6 is Black to play; “What is the result?” Black 1 and Black 3 set up the under-the-stones tesuji. The throw-in at White 4 is also a tesuji and circumvents under the stones. “The solution is a ko, with White taking the ko first.” If White 4 descends, Black continues with the original plan; that variation is the standard under-the-stones end. Failure: if Black proceeds with the tesuji after that descent is omitted, White lives because Black cannot approach at `a`.
- **Why checkable:** Confirm the ko / White-takes-first sentence, the throw-in diagram, and the Failure approach-at-`a` sentence.
- **Notes:** The printed result is ko, with White taking the ko first.

### Under the Stones Problem 7: Black to move and live; ko is not good enough

- **Page:** [UnderTheStonesProblem7](https://senseis.xmp.net/?UnderTheStonesProblem7), `/Solution`, `/Attempts`
- **Claim:** Problem 7 is Black to move and live. The setter: ko is not good enough. Solution Black 1 is the centre point under the Black chain. Easier part: after Black 3, `a` and `b` are miai. Harder part: if White 4 takes the other reply, Black 5 and Black 7 lead to the classical under-the-stones position; at the end `a` and the marked point are miai for life. Attempts record a ko line that costs Black four extra stones, and a later unconditional-life correction.
- **Why checkable:** Confirm “Black to move and live”, “ko is not good enough”, Black 1 in the solution diagram, and the two miai endings.
- **Notes:** The setter requires unconditional life.

### Under the Stones Problem 8: White to kill; main line ataris seven Black stones

- **Page:** [UnderTheStonesProblem8](https://senseis.xmp.net/?UnderTheStonesProblem8) and `/Solution`
- **Claim:** Problem 8 is **White to kill**. The first main-line diagram is White 1 through White 7. The next diagram is White 1 atari: “W1 ataris seven black stones, capturing it.” A variation diagram is printed without commentary. Attempts: unkx80 did not refute Bill’s try, but found a more direct line.
- **Why checkable:** Confirm “White to kill”, the seven-stone atari sentence, and the two main-line diagrams.
- **Notes:** The printed objective is White to kill.

### Under the Stones Problem 9: White to play; ten White stones captured; ko for life for Black

- **Page:** [UnderTheStonesProblem9](https://senseis.xmp.net/?UnderTheStonesProblem9), `/Hint`, `/Solution`
- **Claim:** Problem 9 is White to play, classical title 十王走马势. Hint: the 十 is both the number of Black stones and a hint; the under-the-stones listing is the other hint. Solution: White 1 jumps in. If Black connects, White connects and Black dies with a bent four in the corner. Black therefore cuts; White cuts; shortage of liberties forces Black to capture before atari; White 6 captures four Black stones. White continues donating stones; the last blow is a throw-in. The ending is a ko for life for Black. Ten White stones were captured in the main line.
- **Why checkable:** Confirm White 1, the bent-four-if-connect branch, “W6 captures four Black stones,” the ten-stone count, and “ko for life for Black.”
- **Notes:** The B2 bomber problem is Problem 12.

### Under the Stones Problem 10: Black to play; comb is already alive; result is ko for life for White

- **Page:** [UnderTheStonesProblem10](https://senseis.xmp.net/?UnderTheStonesProblem10) and `/Solution`
- **Claim:** Problem 10 is Black to play. The comb formation is already alive, so the first move is obvious; the remaining question is the end result. Solution diagrams show Black 1 / White 2, then the continuation through Black 5. “The next move to spot is Black 3. This results in a ko for life for White. Apart from the solution sequence, all other Black moves don’t work at all.”
- **Why checkable:** Confirm the comb sentence, Black 3, and “ko for life for White.”
- **Notes:** The printed result is a ko for White’s life.

### Under the Stones Problem 11: Black to play and live; recapture on the left eye and the right eye

- **Page:** [UnderTheStonesProblem11](https://senseis.xmp.net/?UnderTheStonesProblem11), `/Solution`, `/Attempts`
- **Claim:** Problem 11 is Black to play and live, Xuanxuan Qijing problem 260. Solution: Black 1 threatens an eye, White 2, Black 3 secures the eyes on both sides. Left eye: Black 4 recaptures at the marked point. Right eye: Black 4 recaptures at the other marked point. Failure: trying to secure the right eye directly with Black 1 or `a` lets White destroy the left eye. Attempts: another first move also works; if White tries to destroy the left eye, Black makes two eyes on the right.
- **Why checkable:** Confirm “Black to play and live”, the B1–W2–B3 solution, both B4 recapture diagrams, and the direct-right-eye failure.
- **Notes:** The first move chooses how the two eyes are secured.

### Müller 1999 is on the Internet Archive; Alberta URL is 404; nine classes and Δ ≥ F

- **Page:** Martin Müller, *Race to capture: Analyzing semeai in Go*, GPW ’99, 8 pages, dated September 10, 1999. Archive PDF `https://web.archive.org/web/20231117195829/http://webdocs.cs.ualberta.ca/~mmueller/ps/gpw99.pdf` returns 200. Live `https://sites.ualberta.ca/~mmueller/ps/gpw99.pdf` returns 404; `http://webdocs.cs.ualberta.ca/~mmueller/ps/gpw99.pdf` redirects there and also ends at 404.
- **Claim:** Classes 0–8: 0 plain external/plain shared liberties, no eyes; 1 one essential block each, maybe one plain eye, opponent nonessential block in a nakade shape; 2 class 1 but eyes include unsettled nakade; 3 non-plain eyes and/or external liberties equivalent to a plain eye/liberty region; 4 general eyes and/or liberty regions; 5 additional unsafe blocks in liberty regions; 6 more than one essential block per player, forming a chain; 7 general semeai in a completely surrounded local game; 8 local area not completely surrounded by safe stones. Table 1 liberties for eye size 0–7: 0, 1, 2, 3, 5, 8, 12, 17. Liberty count `L = external + eye`. Shared liberties `S`. If both have an eye, `F = S`; if the defender has no eye, `F = S − 1`. Formula: attacker succeeds if **`Δ ≥ F`**. Figure 8 example: `L_B = 7`, `L_W = 11`, `S = 2`, White is attacker, `Δ = 4`, `F = 2`. `WinnerScore(player) = shared + ext(opp) + 2 × stones(opp) − DefensiveMoves(player)`. Figure 15: Black can make seki while White can live with 9 points against Black’s 5; game value `38 |∗| −4 | −45∗`, a 4-point double-sente. Snapback / oiotoshi / ishino-shita can make a first capture fail to secure the stones.
- **Why checkable:** Fetch the archive PDF, confirm 8 pages, the nine class names, Table 1, `Δ ≥ F`, and Figure 15’s `38 |∗| −4 | −45∗`. Confirm both live Alberta URLs return 404. Confirm `docs/sources/` still has no Müller file.
- **Notes:** Allowed files exclude `docs/sources/`, so the PDF was read and not added. Nakamura Formula 2 uses the attacker’s adjustment value of `Cool(G, 2)` instead of a simple liberty count; `F` stays.

## High-value pages still not fully folded after Batch 6

Batch 6 recovered Nakamura book pp. 181–184 from the PDF page renders and folded the Batch 5 remainder: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, `UnderTheStonesProblem1`–`11` solutions, the remaining `?` table cells, and Müller 1999. Still available: `UnderTheStonesProblem12` and its solution (B2 bomber / “bomber sacrifice”; outside the listed 1–11 range), plus the Problem 7/8/9/11 Attempts pages beyond the solution lines cited above. The `?` hrefs on `TableOfNotchers` did not survive the 2009 dump.

## Batch 6 sweep stats

- Nakamura PDF pages re-read for the dropped core: 4 (book pp. 181–184, PDF pp. 5–8), full-page renders plus layout text
- Repo extract still missing those four pages’ CGT core: yes
- SL pages fully read this batch: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, `TableOfNotchers`, `CriticalNotchers`, `UnderTheStonesProblem1`–`11` and their solution subpages
- Müller 1999 pages read from archive renders: 8
- Figure 6 leaf-count correction versus Batch 5: three −2 leaves, not two
- `?` cell correction versus the Batch 5 remainder list: the queried 12-point WN cell is 125WN, not 126WN
- Under the Stones objectives corrected versus a kill-only reading: Problems 2, 3, 7, 11 are life problems; Problem 8 is White to kill; Problem 9 is White to play

## Batch 7 — independent full-page re-read of the Batch 6 remainder items

`NEXT_TASKS.md` on `origin/grok-honinbo` still lists only Round 3. No Round 4 assignment exists. The standing task for this pass is therefore an independent full-page re-read of the four items named after Batch 6: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, the notcher `?` cells, and `UnderTheStonesProblem1`–`11`. Batch 6 already claimed those pages. This batch re-reads them from the CHM HTML, SGF, and diagram PNGs, because `/tmp/sl_mine/text` has no dump for the discussion page, the inferior-plays page, `CriticalNotchers`, or any Under the Stones problem page. Batches 1–6 above are unchanged. This batch adds **26** checkable findings.

Pages read in full: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, `TableOfNotchers`, `CriticalNotchers` and alias `CriticalNotcher`, `UnderTheStones`, `UnderTheStonesProblems`, `UnderTheStonesProblem1`–`11` with every Solution / Hint / Attempts subpage.

### Independent confirmation: the four dump `?` cells are 125WN, 215WW, 511WW, and 511WN

- **Page:** [TableOfNotchers](https://senseis.xmp.net/?TableOfNotchers), HTML of the 2009 dump
- **Claim:** The dump has exactly four status `?` marks, all as `<span class="link">?</span>` with no surviving href. (1) 1abWN row 2 column 5 is `<u>L</u>?` = **125WN**. (2) 2abWW row 1 column 5 is `<u>LD</u>?` = **215WW**. (3) The 511 block prints `<u>511WW</u>? LD`. (4) The same block prints `<u>511WN</u>? L`. The 1abWN row 2 column 6 cell, which would be 126WN, is plain `L`. The preformatted two-space list prints `215WW LD` and `223WN L` with no `?`.
- **Why checkable:** `rg` the four `<span class="link">?</span>` hits in `tableofnotchers.html`. Confirm 1abWN row 2 columns 5 and 6, 2abWW row 1 column 5, and the two 511 lines.
- **Notes:** Batch 4’s remainder list named `126WN`. Batch 6 already corrected that to 125WN. This re-read confirms the HTML, not only the text extract.

### CriticalNotchers `?` is only the 223WN heading; the White-sente list already says 223WN L and 125WN K

- **Page:** [CriticalNotchers](https://senseis.xmp.net/?CriticalNotchers)
- **Claim:** The only status `?` on this page is `<u>223WN notcher</u>?: Alive. Anything weaker is unsettled.` The White-sente critical list later prints `223WN L` with no `?`. The same White-sente list prints `125WN K`, which disagrees with TableOfNotchers’ current `L` for 125WN. KarlKnechtel’s parenthetical asks whether `NN = SW = WS`. The page’s own rule is: an `nklNN` notcher always matches `nklSW` and `nklWS`; if those two differ, the result favours Black, except `511xx`.
- **Why checkable:** Compare the 223WN heading, the White-sente list, and the NN/SW/WS sentence. Confirm TableOfNotchers still prints `125WN` as `L`.
- **Notes:** Alias `CriticalNotcher` is only a redirect to this page.

### Critical-notcher definition, strength order, and the two sente tables

- **Page:** same CriticalNotchers page
- **Claim:** Code is `nklxx`. A notcher is stronger when one or more of `n`, `k`, `l`, or `xx` is greater. Corner order: `SS > SN = NS > SW = WS > WN = NW > WW`. For the sente tables, a critical notcher is alive or lives depending on ko. Every stronger notcher is alive unless it is itself listed and marked `K` or `D`; all other notchers are dead. White-sente critical list: `116WN K`, `116NW D`, `115WS K`, `116WS K`, `115SW D`, `116SW D`, `125WN K`, `125NW L`, `124WS L`, `134WN L`, `133NS L`, `215WN D`, `215NW L`, `215WS D`, `214SW L`, `215SW L`, `223WN L`, `322WW L`, `313WN L`, `411NS L`, `511SW D`, `511NN L`. Black-sente critical list: `116WW L`, `115WN L`, `113WS L`, `125WW L`, `123WN K`, `123NW K`, `133WW K`, `214WW L`, `213WN L`, `223WW L`, `222WN L`, `312WW K`, `312WN K`, `312WS K`, `311NS L`, `411WN L`. The page states that correctness of this list depends on TableOfNotchers.
- **Why checkable:** Copy the two lists and the strength order. Look up `125WN` on both pages and record the `K` vs `L` mismatch.
- **Notes:** The earlier “critical one/two/three-space” bullets on the same page are a coarser frontier (`113WS` unsettled, `223WN?` alive, and so on). The two sente tables are the checkable decision lists.

### TableOfNotchers reading rule, 125WN chart correction, and the 214NW / 215NW statuses

- **Page:** [TableOfNotchers](https://senseis.xmp.net/?TableOfNotchers)
- **Claim:** Flip legs if needed (`124SW` is stored as `142WS`). Rows are left-leg length; columns are right-leg length. `142WS` is row 4 column 2 and is unconditionally alive. The chart differs from the old chart in one named place: **125WN**. The old chart gives `LK`; the current chart gives `L`; the prose says to follow the link in the table, but the dump `?` has no href. Two-space list: `214NW LK`, `215NW L`. Three-space list includes `312WN KD` and `313WN LK`. “Not really notchers”: `411WW D`, `411NN/NS/SS L`, `511WS LD`, `511NN/NS/SS L`.
- **Why checkable:** Look up `142WS`, `125WN`, `214NW`, `215NW`, `312WN`, and `411NN` on the page.
- **Notes:** `KD` appears on 1abWN (`123WN`, `132WN`) and 1abWW (`133WW`) as well as `312WN`.

### Discussion conversion: miai value = 2 × second normal-value number − 1

- **Page:** [MiaiValuesList/Discussion](https://senseis.xmp.net/?MiaiValuesList%2FDiscussion), section `1.00 or 0.92 ?`
- **Claim:** blubb converts from the normal-value tree by **`miaiV = 2 × normV2 − 1`**, where `normV2` is the second number of the normal value, and gets miai value **1.00** for the two-stone capture. Bill: that capture “is a 1 point move, and it is ambiguous.” The three-stone capture listed at 1.92 “is gote.”
- **Why checkable:** Apply the printed conversion to a normal-value pair whose second number is 1 and confirm 1.00. Confirm Bill’s ambiguous / gote sentences.
- **Notes:** Batch 6 recorded Bill’s 1.00 / 1.92 remarks. The conversion formula itself was not folded.

### After the potential-point capture, White `a` is a zero-point move unless ambient temperature exceeds 1/3

- **Page:** same discussion page, “Capture and take away potential point”
- **Claim:** Calvin first reads the position as needing White `a` to be sente, leaving a 1/3-point end. cynewulf: if White plays `a` while ambient temperature is **above 1/3**, Black ignores and plays a larger move; otherwise Black connects, or plays a move of equivalent size. Calvin then restates: after Black 1, White `a` is a zero-point move. Bill’s bookkeeping remains: the marked pairs are miai, so the position has miai value **−1**, or is a **0-point sente for White**.
- **Why checkable:** Confirm the 1/3 ambient-temperature threshold and both of Bill’s bookkeeping sentences.
- **Notes:** Batch 6 recorded the −1 / 0-sente bookkeeping. The 1/3 threshold is the missing checkable clause.

### Andre’s 1.92 tree leaves: 5, 3 1/3, 2, and 0; the list value is a difference, not the root count

- **Page:** same discussion page, section `1.92`
- **Claim:** Andre’s printed tree is root **1 11/12** over **3 5/6** and **0** (`X O O O O O`, no prisoners). Node 3 5/6 is over **5** (`X . . X X O`, 3 prisoners) and **2 2/3**. Node 2 2/3 is over **3 1/3** (`X . X O . O`, 2 prisoners) and **2** (`X . O O . O`, 2 prisoners). “The 1 11/12 is not the 1 11/12 in this diagram, but the difference between the 1 11/12 and the 3 5/6.” Karl’s unrounded values: **1/3** for one stone, **25/24** for two stones, **2 − 1/48** for three stones, and **`n − 13/12 + 2^(−n−1)`** for `n ≥ 3`. Bill: the 5 case has no further move; the 2 case is a ko threat.
- **Why checkable:** Recompute the parent means from those four leaves if the tree is treated as averaging, then confirm Andre’s difference sentence. For `n = 3`, Karl’s formula is `3 − 13/12 + 1/16 = 2 − 1/48`.
- **Notes:** Batch 6 recorded the difference sentence and Karl’s formula. The four printed leaf counts and prisoner captions were not folded.

### Parent stays between grandchildren: A ≤ P ≤ B; averaging clips to the lower child when A ≫ B

- **Page:** same discussion page, Andre / Robert / Karl / Bill
- **Claim:** Andre: parent of `(A+B)/2` and `C` is usually `0.5 C + 0.25 (A+B)`. If `A` is much larger than `B`, and `B > C`, the value of the parent is **`B`**, the lowest of the two. Robert: parents average their children but must stay between grandchildren, **`A ≤ P ≤ B`**. That is why the worked node under 4 is 3, not `2 + 1/4 + 1/96`. Bill’s four-leaf form with `D ≥ E ≥ F ≥ G` is `E ≥ A ≥ F`, and Karl’s evaluation `max(F, min(E, (D+E+F+G)/4))` is accepted “subject to the restraints.”
- **Why checkable:** On Robert’s tree, replace the clipped 3 by `2 + 1/4 + 1/96` and confirm it violates `A ≤ P ≤ B`. Recompute Karl’s clip on a four-leaf example.
- **Notes:** Batch 6 recorded Karl’s four-leaf formula. The grandchild inequality and Andre’s “lowest of the two” clip are the same constraint in two writings.

### Method of multiples: 4 × 3 > 4 + 4 + 1 + 0 checks a sente follow-up

- **Page:** same discussion page, Robert / Bill notation thread
- **Claim:** A sente follow-up does not change a position’s miai value, so Robert’s corrected tree copies **3** under the left child of 4, not 3.5. White’s second thrust is checked as sente by **`4 × 3 > 4 + 4 + 1 + 0`**. Bill’s corrected diagram for the same `a` position is headed **1.0**, with tree 4 over 5 and 3, and 3 over 4 and **25/48**. Bill: `{1 | 0}` and `{0 | 1}` are two different games; only the second is the number 0.5. A 1/32-point mistake can cost a whole point (`Numbers`).
- **Why checkable:** Evaluate the four-copy inequality. Confirm the 25/48 leaf and the two writings of 0.5.
- **Notes:** The 25/48 leaf is the same quantity Robert later expands through −47/24, −53/12, −6, −17/6, −4, −5/3, −7/3, −1, 0, 1, 1/2.

### Unpruned consistent tree after Bill’s erase: 1.5 (1.5) over 3 (1) and 0, with follower 1.25 (2.25)

- **Page:** same discussion page, Bill’s worked pruning example
- **Claim:** The gote-filled start is root **1.3125 (1.3125)** over **2.625 (1.375)** and **0**. After erasing inconsistent means from the top and rebuilding, the simplified tree is **1.5 (1.5)** over **3 (1)** and **0**, leaves **4** and **2**. The full unpruned tree with the same correct means is 1.5 (1.5) over 3 (1) and 0; 3 over 4 and **1.25 (2.25)**; 1.25 over **3.5 (1.5)** and **−1**; 3.5 over **5** and **2**. Values percolate up from the leaves. If there are no kos, there is only one tree with correct values. Robert’s over-pruned tree 1.75 (1.75) is consistent in the weak sense that temperature never increases, and is still wrong.
- **Why checkable:** Follow the printed trees from 1.3125 to the simplified 1.5 / 3 / 0 / 4 / 2, then restore the unpruned 1.25 (2.25) branch and confirm the means still match.
- **Notes:** Batch 6 recorded the simplified tree. The unpruned follower values and the “no kos ⇒ unique correct tree” sentence were not folded.

### Abe tree stops at the stable follower 4; eight-copy sum is 23 1/3

- **Page:** same discussion page, Abe Dramatic Moments p. 68
- **Claim:** Abe’s position is worth **`2 + 11/12 = 3 − 1/12`**. Robert’s naive tree shows temperature rising from **2/3** to **1**. Eight copies, Black starting: `4×4 + 4×0 + 2×3 − 2×1 + 2 1/3 + 1 = 23 1/3 = 8 × (3 − 1/12)`. Bill: stop at a stable follower. The simplified tree keeps 3 − 1/12 over 6 − 1/6 and 0; 6 − 1/6 over 7 and 5 − 1/3; 5 − 1/3 over 5 + 1/3 and then the stable leaf **4**. A common reversal is the hanetsugi.
- **Why checkable:** Recompute the eight-copy sum. Confirm the simplified tree ends at 4, not at the later 5 / 3 / 6 / 4 / 7 / 5 branch.
- **Notes:** Batch 6 recorded the value and the eight-copy check. The simplified leaf 4 is the checkable stopping point.

### Inferior plays: Bill now says an inferior gote is worth what it gains; the crawl still has no list value

- **Page:** [DoInferiorPlaysHaveValues](https://senseis.xmp.net/?DoInferiorPlaysHaveValues)
- **Claim:** The page opens with Bill reversing his earlier view: “inferior plays do have values. An inferior gote is worth whatever it gains.” The remaining question is how much an inferior sente is worth; the most important number is how much it loses. The worked crawl assumes **infinite White territory to the right**. Bill still refuses a catalogue miai value for that crawl: if the crawl were 3, the preventing play would also be 3, but the monkey jump / preventer is **4.42**. Charles’s 3.71 figure is rejected. Later Bill assigns the crawl a losing-sente reading, either **3-point** or **1.42-point**.
- **Why checkable:** Confirm the opening “do have values” sentence, the infinity assumption on both crawl diagrams, the 4.42 preventer, and Bill’s refusal of a catalogue value.
- **Notes:** Batch 6 recorded the 4.42 / no-catalogue-value result. The opening reversal and the infinity hypothesis were not folded.

### Losing-sente arithmetic: s > 2.92 gains better than 1.5; tenuki versus monkey jump is s <?> 2.21

- **Page:** same inferior-plays page
- **Claim:** After crawl exchange, Black has lost **1.42** on average (gained 3, White took 4.42). Comparison `s − 1.42 <?> 4.42 − s` reduces to **`s <?> 2.92`**. When `s > 2.92`, the losing sente “gains better than 1.5 points.” Tenuki is even better, gaining **2.92**. Tenuki versus monkey jump: `s <?> 4.42 − s`, reducing to **`s <?> 2.21`**. Compare the value of sente with half the miai value of a play. The sente monkey jump is never reached, because White plays tenuki. A losing sente can still be correct on a whole board.
- **Why checkable:** Reduce both inequalities. Confirm the 1.5-point and 2.92-point gain sentences and the tenuki reply to the sente monkey jump.
- **Notes:** Batch 6 recorded the two thresholds. The 1.5-point gain and the “never get there” sente-monkey-jump sentence were not folded.

### Under the Stones definition: a play in a point freed by capture of one’s own stones

- **Page:** [UnderTheStones](https://senseis.xmp.net/?UnderTheStones), [UnderTheStonesProblems](https://senseis.xmp.net/?UnderTheStonesProblems)
- **Claim:** A play under the stones (ishi-no-shita; Chinese 倒脱靴 / 脱骨) is a play in a space freed because some of one’s own stones have been captured. Beginner Exercise 55: Black can sacrifice four stones at B1; playing B1 at 2 does not save the group; after White captures four, Black recaptures **two** White stones and lives. The problem index lists Problems 1–12. Problems 1–11 are the assigned range.
- **Why checkable:** On the Beginner Exercise 55 diagrams, confirm the four-stone sacrifice, the failed play at 2, and the two-stone recapture.
- **Notes:** Batch 3 already folded the tesuji definition. This restates the two-stone recapture count used by the later problems.

### Problem 1: Black to kill; first-line 1–6, then the inside recapture

- **Page:** [UnderTheStonesProblem1](https://senseis.xmp.net/?UnderTheStonesProblem1) and `/Solution`
- **Claim:** Objective: **Black to kill**. Intermediate, from a Chinese book. JamesA’s first solution diagram is the first-line sequence Black 1, White 2, Black 3, White 4, Black 5, White 6. SGF of that diagram: `Bgr Whs Bfr Wgq Bes Wds`. Part 2 is a single Black play inside the White shape, SGF `Bfr`, occupying the point freed after the first-line stones are captured.
- **Why checkable:** Play the six-move first-line sequence on the starting diagram, then the inside recapture. Confirm the objective line “Black to kill.”
- **Notes:** The solution page prints no Failure caption.

### Problem 2: Black to live; corner 1–8, then the throw-in; wrong first point leaves no room

- **Page:** [UnderTheStonesProblem2](https://senseis.xmp.net/?UnderTheStonesProblem2) and `/Solution`
- **Claim:** Objective: **Black to live**. JamesA’s first diagram is the corner sequence 1–8: Black 1 on the first line, White 2 at the 1-1, then 3–8 filling the corner. SGF: `Bbn Wbm Bao Wam Bds Wan Bas Waq`. Part 2 is the throw-in `Bbo`. Failure SGF: `Bao Wbn Bds Wan Bas Waq` — Black starts at the other corner point. Dieter: Black 1 at the marked White stone is the key; the other first point leaves insufficient room for throwing in the recapturing stone.
- **Why checkable:** Play both first moves. Confirm only the first-line start leaves a throw-in point after the capture.
- **Notes:** The printed failure is the wrong key point, not a later misplay.

### Problem 3: Black to live; JamesA’s line fails; B1 and B3 may be inverted

- **Page:** [UnderTheStonesProblem3](https://senseis.xmp.net/?UnderTheStonesProblem3) and `/Solution`
- **Claim:** Objective: **Black to live**. Advanced; Go Seigen book, first problem. JamesA’s “Does this work?” SGF is `Bcs Wes Ban Wds Baq Was`, then part 2 `Bcr`. Failure SGF `Baq Wes`, caption “W2 puts Black on the spot,” labels `an:a` and `as:b`. Dieter’s Var 1 SGF `Bas Wds Ban Wcs`: W4 at the circled point, B5 at the squared point; “The order of B1 and B3 can be inverted.”
- **Why checkable:** Play JamesA’s first line and the Failure `Baq Wes` line. Swap B1 and B3 on Dieter’s variation and confirm both orders are claimed to work.
- **Notes:** The objective is life.

### Problem 4: Black to play; result is ko; after a answered threat, under-the-stones does not kill

- **Page:** [UnderTheStonesProblem4](https://senseis.xmp.net/?UnderTheStonesProblem4) and `/Solution`
- **Claim:** Objective: **Black to play**. Solution opens “This is a ko.” Ko-starting SGF: `Bcs Wfs Bfo Wds Bes`. If White 6 is a ko threat and Black answers, Black cannot kill by playing under the stones. Continuation 1: `Wds Bbs Was`. Continuation 2: `Bcr`, label `es:a`; White is alive because of the second eye at `a`. White 2 on the “resistance” diagram is not best; Black 7 is under the circled Black stone. If Black ignores a later ko threat and takes, the reply variations use labels `a`–`f`: one line captures four Black stones by double cut; the other makes `f` and `b` miai for White’s second eye.
- **Why checkable:** Play the five-move ko start. After an answered threat, play Continuation 2 and confirm the eye at `a`. Confirm the four-stone double-cut sentence.
- **Notes:** The printed result is a ko. Xuanxuan Qijing problem 10 references this page.

### Problem 5: Black to play; Diagram 1 is ten numbered moves with 11 at `a`; `a` and `b` are miai

- **Page:** [UnderTheStonesProblem5](https://senseis.xmp.net/?UnderTheStonesProblem5) and `/Solution`
- **Claim:** Objective: **Black to play**. Expert; Gokyo Seimyo volume 3 problem 55. Solution Diagram 1 SGF has ten moves `Bga Wfa Bha Wib Bja Wia Bfb Wfc Beb Wec` and label `da:a`; the caption is “11 at a”. Diagrams 2–5 continue the main line. Error diagram is a ko. Chen asks whether White `b` instead of `a` grants life. unkx80: Black can play B3 and B5; then **`a` and `b` are miai**. Life? SGF: `Bga Wha Beb Wfb Bec`, labels `da:b` and `fa:a`.
- **Why checkable:** Count the ten numbered stones on Diagram 1 and the labelled point `a`. Play the Life? line and confirm the miai reply.
- **Notes:** The page does not name the shape “bulky five.”

### Problem 6: Black to play; ko with White taking first; W4 throw-in circumvents under the stones

- **Page:** [UnderTheStonesProblem6](https://senseis.xmp.net/?UnderTheStonesProblem6) and `/Solution`
- **Claim:** Objective: **Black to play**; “What is the result?” Setup SGF: `Bab Wba Bac` — Black 1 and Black 3 set up under the stones. White’s throw-in `Wad Bae Waf` circumvents that tesuji. Next diagram is a single Black stone taking the ko; “The solution is a ko, with White taking the ko first.” If White 4 descends, Black continues the original plan; that variation is the standard under-the-stones end. Failure: if Black proceeds with B7 and B9 after the throw-in is omitted, White lives because Black cannot approach at `a` (label `bd:a`).
- **Why checkable:** Play the setup, the throw-in, and the ko take. Confirm White takes the ko first. On the Failure diagram, confirm the approach point `a` is unavailable.
- **Notes:** The printed result is ko, White first.

### Problem 7: Black to move and live; ko is not good enough; two miai endings

- **Page:** [UnderTheStonesProblem7](https://senseis.xmp.net/?UnderTheStonesProblem7), `/Solution`, `/Attempts`
- **Claim:** Objective: **Black to move and live**. Expert. Setter: ko is not good enough. Solution Black 1 is the first-line centre point under the Black chain, SGF `Bis`. Easier part: after White 2 / Black 3, points `a` and `b` are miai (`hr:a`, `ks:b`). Harder part: if White takes the other reply, Black 5 and Black 7 lead to the classical under-the-stones position; at the end `a` and the marked point are miai for life (label `lr:a`). Attempts: a wrong Black 3 leads to ko and costs Black four extra stones. A later continuation claims two eyes, then a ko after White’s other descent; unkx80 first says Black can still live unconditionally, then retracts: “Eh... my mistake.” The Attempts page ends with a living diagram whose Black 3 is at the circled point.
- **Why checkable:** Play `Bis`. Confirm both miai endings on the solution page. On Attempts, confirm the four-extra-stones ko sentence and unkx80’s retraction.
- **Notes:** Batch 6 recorded “a later unconditional-life correction.” The Attempts page first offers that correction and then withdraws it; the living line that remains is the circled-point Black 3.

### Problem 8: White to kill; main-line W1 ataris seven Black stones

- **Page:** [UnderTheStonesProblem8](https://senseis.xmp.net/?UnderTheStonesProblem8), `/Solution`, `/Attempts`
- **Claim:** Objective: **White to kill**. Advanced; also on the Xuanxuan Qijing path, between problems 268 and 270. Main-line SGF: `Whb Bib Wia Bja Wha Bgb Wic Bga` (White 1 through Black 8). Next diagram is a single White atari: “W1 ataris seven black stones, capturing it.” Variation SGF: `Whb Bib Wia Bjb Wic Bja Wha Bdc Wkb`. Attempts: Bill’s try was not refuted; unkx80’s solution is more direct. Bill: under some conditions Black has sente to connect against the attempt, which would not be sente under the solution.
- **Why checkable:** Play the eight-move main line, then the seven-stone atari. Confirm the objective “White to kill.”
- **Notes:** Batch 4 cited this problem as the bent-three sacrifice example. The seven-stone count is the checkable kill.

### Problem 9: White to play; connect loses to bent four; ten White stones captured; ko for Black’s life

- **Page:** [UnderTheStonesProblem9](https://senseis.xmp.net/?UnderTheStonesProblem9), `/Hint`, `/Solution`, `/Attempts`
- **Claim:** Objective: **White to play**. Expert. Classical title 十王走马势. Hint: 十 is both the number of Black stones and a hint; the under-the-stones listing is the other hint. Solution: White 1 jumps in, SGF `Wns`. If Black connects, White connects and Black dies with a **bent four in the corner**. Black therefore cuts; White cuts; shortage of liberties forces Black to capture before atari; **White 6 captures four Black stones** (`Bms Wrr Bks Wqp Bps Wsr`). White continues donating stones; the last blow is a throw-in. Ending: **ko for life for Black**. Main line captures **ten White stones**. Attempts: starting from the other side, if Black plays at White 3 then Black dies after White at 2 with a bent four; later, Black is short of liberties and cannot take that point, and White’s throw-in gives ko.
- **Why checkable:** Play White 1. Take the connect branch and confirm bent four. Take the cut branch and count four captured Black stones, then ten captured White stones on the main line.
- **Notes:** The B2 bomber problem is Problem 12, outside this batch’s 1–11 range.

### Problem 10: Black to play; comb is already alive; B3 is the key; ko for White’s life

- **Page:** [UnderTheStonesProblem10](https://senseis.xmp.net/?UnderTheStonesProblem10) and `/Solution`
- **Claim:** Objective: **Black to play**. The comb formation is already alive, so the first move is obvious. First solution diagram SGF: `Bhs Wgs`. Second diagram: `Bjr Wjs Bis Wkr`. “The next move to spot is Black 3. This results in a ko for life for White. Apart from the solution sequence, all other Black moves don’t work at all.”
- **Why checkable:** Play Black 1 / White 2, then Black 3. Confirm the ko-for-White-life sentence and the “all other Black moves” sentence.
- **Notes:** The printed result is a ko for White’s life.

### Problem 11: Black to play and live; B1–W2–B3, then recapture on either eye

- **Page:** [UnderTheStonesProblem11](https://senseis.xmp.net/?UnderTheStonesProblem11), `/Solution`, `/Attempts`
- **Claim:** Objective: **Black to play and live**. Xuanxuan Qijing problem 260. Solution SGF: `Bka Wia Bna` — Black 1 threatens an eye, White 2, Black 3 secures eyes on both sides. Left eye: White takes, Black recaptures at the circled point. Right eye: White takes, Black recaptures at the other circled point. Failure: Black 1 or `a` directly at the right eye is met by White 2; White then has `x` and `y` as miai to destroy the two potential eyes. Strongest resistance B5 still leaves only a gote eye on the left; after White 8 Black is stuck with the same miai. Attempts: another first move also works; if White tries to destroy the left eye, Black makes two eyes on the right. The Attempts header says “solution 2” was moved from `/Solution` and points at a refutation note.
- **Why checkable:** Play `Bka Wia Bna` and both recapture diagrams. Play the direct-right-eye failure and confirm the `x`/`y` miai.
- **Notes:** The first move chooses how the two eyes are secured. The Attempts first-move alternative is a second living line, not a refutation of the main solution.

### Under the Stones 1–11 result taxonomy

- **Page:** synthesis of the eleven problem pages and their solution subpages
- **Claim:** Checkable objective / result pairs: P1 Black to kill, first-line sacrifice then inside recapture; P2 Black to live, corner throw-in; P3 Black to live, B1/B3 invertible; P4 Black to play, ko; P5 Black to play, miai `a`/`b` after the long sequence; P6 Black to play, ko with White taking first; P7 Black to move and live, unconditional life required; P8 White to kill, seven-stone atari; P9 White to play, ko for Black’s life after ten White captures; P10 Black to play, ko for White’s life; P11 Black to play and live, two recapture eyes. Life problems are P2, P3, P7, P11. Kill problems are P1 and P8. Ko results are P4, P6, P9, P10. P5 asks only Black to play.
- **Why checkable:** Read each problem page’s objective line and each solution page’s result sentence, then match this table.
- **Notes:** A kill-only reading of the series disagrees with P2, P3, P7, and P11.

## High-value pages still not fully folded after Batch 7

Batch 7 independently re-read the four items named after Batch 6 and folded the SGF / diagram sequences, the extra discussion formulas, the critical-notcher sente tables, and the Problem 7/8/9/11 Attempts pages. Still available: `UnderTheStonesProblem12` and its solution (B2 bomber / “bomber sacrifice”; outside the listed 1–11 range). The `?` hrefs on `TableOfNotchers` and the `223WN` heading still did not survive the 2009 dump.

## Batch 7 sweep stats

- Text-dump files missing for this assignment: `MiaiValuesList/Discussion`, `DoInferiorPlaysHaveValues`, `CriticalNotchers`, all `UnderTheStonesProblem*` pages
- HTML pages fully read: discussion, inferior plays, TableOfNotchers, CriticalNotchers, CriticalNotcher alias, UnderTheStones, UnderTheStonesProblems, Problems 1–11 and every Solution / Hint / Attempts subpage
- Dump `?` status cells confirmed: 4 (`125WN`, `215WW`, `511WW`, `511WN`); `126WN` is plain `L`
- Under the Stones solution SGFs consulted: every diagram SGF linked from Problems 1–11 and their subpages
- Problem 7 Attempts correction versus Batch 6: the unconditional-life claim is later retracted; the living line that remains is Black 3 at the circled point
- New checkable findings this batch: 26

## Batch 8 — UnderTheStonesProblem12 and the remaining Batch 7 thin item

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 4. No Round 5 heading and no `NEW_ASSIGNMENT` exist. The standing task for this pass is therefore the item named after Batch 7: `UnderTheStonesProblem12` and its solution. The latest remainder list names no other unread SL page. The `?` hrefs on `TableOfNotchers` and the `223WN` heading still have no surviving dump links, and live `UnderTheStonesProblem12/Attempts` returns 404. Batches 1–7 above are unchanged. This batch adds **12** checkable findings.

Pages read in full: `UnderTheStonesProblem12`, `UnderTheStonesProblem12/Solution`, the three linked SGFs and diagram PNGs, `UnderTheStonesProblems` (index still ends at Problem 12), `B2Bomber` plus `/Discussion` and `/Escort` as the named source of the sacrificed shape, alias `DeadShape` → `KillingShapes`, and `Snapback` as the tactic named in the solution caption. Live SL still prints the same problem and solution text; the living B2 page title is now `ThePowerOfTheB2Bomber`.

### Problem 12: Black to play; Advanced; named bomber sacrifice; Attempts page absent

- **Page:** [UnderTheStonesProblem12](https://senseis.xmp.net/?UnderTheStonesProblem12)
- **Claim:** Objective line is only **Black to play**. Difficulty **Advanced**. Keywords Life & Death, Problem. unkx80 composed it because the 2009 April’s Fool article of the week was the B2 Bomber, calls it a relatively easy under-the-stones problem, and names it **bomber sacrifice**. The dump lists `<u>Attempts</u>?` with no href, and a real Solution link. Live SL still has the Attempts `?` edit link; `UnderTheStonesProblem12/Attempts` returns **404**. The problem index lists Problems 1–12 and stops.
- **Why checkable:** Read the objective, difficulty, name sentence, and Attempts/Solution list. Request the Attempts URL and confirm 404. Confirm the index has no Problem 13.
- **Notes:** Batch 7 recorded that Problem 12 sat outside the 1–11 range. The printed objective does not say “kill” or “live”; the solution supplies the dead-shape result.

### Starting diagram: six-stone B2 inside White, one shared liberty at `hr`

- **Page:** same Problem 12 page; SGF `c8347f5fc5b85a57381de4a70d112526`
- **Claim:** Setup SGF `PL[B]`, Black `ho io jo ko hp lp fq gq iq lq nq fr ir jr mr is js ks`, White `ip jp hq jq gr kr lr hs ls`. The sacrificed Black group is the six stones `iq ir jr is js ks`, a rotated B2 / flying-wing of two empty triangles. That group has **one** liberty, `hr`. White `hq` also has one liberty, the same point `hr`. White `gr` and `hs` each have two liberties, one of them `hr`.
- **Why checkable:** Load the setup SGF. Count liberties of the six-stone Black group and of White `hq`. Confirm both are 1 and share `hr`.
- **Notes:** The isolated humour-page B2 has 10 liberties. This problem’s B2 is already reduced to one liberty, which is why the snapback throw-in works.

### B2 Bomber page is April’s Fool satire; the only shape fact Problem 12 uses is the six-stone wing

- **Page:** [B2Bomber](https://senseis.xmp.net/?B2Bomber) (dump); live title `ThePowerOfTheB2Bomber`; discussion and escort subpages
- **Claim:** The dump page is keyworded **Humour**. The canonical diagram is six Black stones `cc dc ec cd dd ce`. An isolated copy of that shape has **10** liberties. ekberg’s parenthetical is the geometric joke: the shape contains two empty triangles. The L&D section of the same humour page sacrifices a corner B2 and claims White dies with bent four; that sequence is a joke page, not the Problem 12 solution. Discussion: Lynx says the humour is that the shape is bad and is treated as strong. Escort: empty triangles used as “fighters.” Problem 12’s B2 list on the humour page names this problem **Bomber sacrifice**.
- **Why checkable:** Count the six stones and ten liberties on the humour diagram. Confirm the Problem 12 six-stone set is the same shape rotated. Do not treat “10 is power”, Differential Influence, or “adds 4 to your kyus” as L&D formulas.
- **Notes:** Live SL retitled the page; the 2009 dump still uses `B2Bomber`.

### Solution diagram 1: Black 1 at `hr` captures White `hq` and leaves seven Black stones with one liberty

- **Page:** [UnderTheStonesProblem12/Solution](https://senseis.xmp.net/?UnderTheStonesProblem12%2FSolution); SGF `7cb294f9d72171a67715885abb875664`
- **Claim:** Caption: **W2 at** the white stone with a circle. SGF: circle `CR[hq]`, Black 1 `B[hr]`. Black 1 occupies the shared liberty, captures the one White stone `hq`, and joins the six-stone B2. The resulting Black group is **seven** stones `hr iq ir is jr js ks` with **one** liberty, `hq`. The solution prose: “By flying head-long into the snapback, the B2 bomber goes into stealth mode...”
- **Why checkable:** Play `B[hr]` on the setup. Confirm capture of `hq` only, seven Black stones connected, and sole liberty `hq`.
- **Notes:** This is the Snapback page’s defining pattern: a capture that leaves the capturing stones with one liberty, immediately retaken.

### White 2 at the circled point recaptures those seven Black stones

- **Page:** same solution page; Snapback definition on [Snapback](https://senseis.xmp.net/?Snapback)
- **Claim:** White 2 plays at `hq`, the point Black 1 just vacated-by-capture / left as the only liberty. White captures **seven** Black stones: `hr iq ir is jr js ks`. Snapback page: Black can capture the circled White stone, but that leaves the marked Black stones with one liberty, so White immediately retakes them. Japanese name on that page: *utte-gaeshi*.
- **Why checkable:** After Black 1, play White at `hq`. Count seven captured Black stones. Confirm the B2 and Black 1 are gone and White `hq` is back.
- **Notes:** Batch 1 recorded that snapback is an odd cycle, not ko. This problem is a seven-stone instance of that tactic used as a sacrifice.

### Black 3 plays under the stones at `ir`; White must connect at `hr`

- **Page:** same solution page; SGF `fa3d88ee5f76ab53b48a92f52fa01f97`
- **Claim:** Second diagram labels `iq:a`, `jr:b`, `is:c` and plays `B[ir] W[hr] B[js]`. Black 3 at `ir` is the under-the-stones play in the space freed by White’s recapture. Fwiffo: “White must connect at W4 to prevent black from pushing there.” After Black 3, White `gr` still has liberties `gs` and `hr`, and White `hq` has liberty `iq`. If White omits `hr` and Black plays `hr`, White `gr` is in **atari** with sole liberty `gs`.
- **Why checkable:** After the seven-stone recapture, play Black `ir`. Play White `hr` and confirm the connection. Alternatively play Black `hr` and confirm `gr` has one liberty.
- **Notes:** The second-diagram caption is the stealth-plane joke; the checkable sentence is the W4 connection requirement.

### After Black 5 at `js`, `b` and `c` are miai to make a dead shape; `a` is a connection point

- **Page:** same solution page
- **Claim:** After `B[ir] W[hr] B[js]`, Fwiffo: **`b` and `c` are miai** to create a dead shape inside. White would need to connect at **`a`** because the left part of the group could be put in atari, so `a` does **not** count as part of the eye-space. Alias `DeadShape` redirects to `KillingShapes`. After Black 5, the left White group `gr hq hr hs` has liberties `gs`, `a=iq`, `c=is`. If Black plays `c`, that group’s liberties drop to `gs` and `a`. If White still does not connect at `a`, Black `a` puts the left group in atari with sole liberty `gs`.
- **Why checkable:** Play the five-move solution. Confirm labels `a/b/c`. Play Black `c` then Black `a` with White omitting `a`, and confirm the one-liberty atari. Confirm `DeadShape` is an alias of `KillingShapes`.
- **Notes:** The miai is Black’s: whichever of `b` or `c` White does not take, Black can take, and the remaining interior is a killing shape once `a` is treated as a connection rather than an eye.

### One killing continuation: Black `b`, White `a`, Black `c`, White extends, Black `gs` ataris

- **Page:** continuation of the same dead-shape claim, played on the solution board
- **Claim:** After Black 5, the line Black `jr` (`b`), White `iq` (`a`), Black `is` (`c`) connects the left and top White stones into one group with liberties `gs`, `kp`, `kq`. If White then plays `kp`, Black `gs` puts that group in atari with sole liberty `kq`. The symmetric miai line is Black `c`, White `a`, Black `b`, which leaves the same three liberties `gs`, `kp`, `kq`.
- **Why checkable:** Play both miai orders. After the first order, play White `kp` and Black `gs` and count one remaining liberty.
- **Notes:** The solution page stops at the miai / dead-shape sentence and does not print this capturing continuation. The continuation is the board check of that sentence.

### If White takes `b` or `c` first after Black 5, Black takes the other miai point

- **Page:** same solution board
- **Claim:** White to play after Black 5 can occupy `b=jr` or `c=is`. If White plays `b`, Black `c` leaves the left group with liberties `gs` and `a` only. If White plays `c`, Black `b` likewise leaves the left group needing the `a` connection. In both cases `a` remains the connection that Fwiffo excludes from the eye-space.
- **Why checkable:** After Black 5, play White `jr` then Black `is`, and White `is` then Black `jr`. Count the left group’s remaining liberties.
- **Notes:** White first at `a` connects left to top, after which Black still has the `b`/`c` miai.

### Under the Stones 1–12 result taxonomy, with Problem 12 added

- **Page:** synthesis of [UnderTheStonesProblems](https://senseis.xmp.net/?UnderTheStonesProblems) and the twelve solution pages
- **Claim:** Batch 7’s 1–11 table stays: life P2 P3 P7 P11; kill P1 P8; ko P4 P6 P9 P10; P5 asks only Black to play. Problem 12 also asks only **Black to play**. Its solution is a seven-stone snapback sacrifice of the B2, an under-the-stones Black 3, forced White connection at W4, then miai `b`/`c` for a dead shape. That is a kill / dead-shape result, not a life problem and not a printed ko.
- **Why checkable:** Read Problem 12’s objective and Fwiffo’s dead-shape sentence, then place P12 next to the Batch 7 table.
- **Notes:** A kill-only reading of the whole series still disagrees with P2, P3, P7, and P11. P12 belongs with the kill results.

### Live SL matches the dump solution; Attempts still does not exist

- **Page:** live `https://senseis.xmp.net/?UnderTheStonesProblem12` and `/Solution`
- **Claim:** Live problem text still says Black to play, Advanced, bomber sacrifice, Attempts `?`, Solution. Live solution still prints both diagram captions and Fwiffo’s W4 / miai / dead-shape / `a`-connection paragraph. Live Attempts URL returns 404. The living problem page was last edited 2019-11-18; the solution page last edited 2009-04-22. The dump SGF hashes match the live diagram hashes.
- **Why checkable:** Fetch both live pages and the Attempts URL. Compare the Fwiffo paragraph and the two SGF hashes with the dump.
- **Notes:** The only live naming change that affects this problem is the B2 article title `ThePowerOfTheB2Bomber`.

### Remaining dump limitation: notcher `?` hrefs and Problem 12 Attempts

- **Page:** [TableOfNotchers](https://senseis.xmp.net/?TableOfNotchers), [CriticalNotchers](https://senseis.xmp.net/?CriticalNotchers), Problem 12 Attempts
- **Claim:** After Batch 7 the only named unread page was Problem 12. That page and its solution are now read. Still unavailable as pages: the four `TableOfNotchers` `?` hrefs, the `223WN` heading `?` href, and `UnderTheStonesProblem12/Attempts`. None of those three is a surviving HTML page in the 2009 dump or on the live wiki.
- **Why checkable:** Search the dump HTML for the `?` spans. Request the live Attempts URL. Confirm Batch 8 read Problem 12 and `/Solution`.
- **Notes:** Further SL depth would be new pages, not a remaining item on the Batch 7 list.

## High-value pages still not fully folded after Batch 8

Batch 8 read `UnderTheStonesProblem12` and `/Solution` in full, including SGFs, diagram PNGs, the live pages, and the B2 / snapback / dead-shape pages those texts cite. The Batch 7 remainder is closed. Still unavailable: the `?` hrefs on `TableOfNotchers` and the `223WN` heading, and `UnderTheStonesProblem12/Attempts` (dump `?`, live 404). No further Under the Stones problem page is listed on the index.

## Batch 8 sweep stats

- Round check: `NEXT_TASKS.md` still Round 4; no Round 5 / `NEW_ASSIGNMENT`
- HTML pages fully read: Problem 12, Problem 12/Solution, UnderTheStonesProblems, B2Bomber, B2Bomber/Discussion, B2Bomber/Escort, DeadShape alias, Snapback
- Problem 12 SGFs consulted: setup, solution diagram 1, solution diagram 2
- Snapback capture counts: Black 1 takes 1 White stone; White 2 takes 7 Black stones
- Live Attempts URL: 404
- Batches 1–7 prefix sha256 before this append: `40786f7be1f30a35f12468b078cc7d4ba4cdb5118698b6a744f31ff2c2d36b7d`
- New checkable findings this batch: 12

## Batch 9 — remaining high-value SL pages after the Batch 8 remainder closed

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s three seki/extractor questions are unanswered, so this pass does not edit `seki.py`, `eyeshape_liberties.py`, or `tests/test_seki_adversarial.py`. Batch 8 closed the named Under-the-Stones remainder. This batch mines high-value pages that earlier remainder lists never named and that Batches 1–8 had not read in full. Batches 1–8 above are unchanged. This batch adds **26** checkable findings.

Pages read in full from the 2009 CHM dump, including SGF diagrams where the HTML is diagram-led: `APathologicalSeki`, `CanASekiHaveDamezumari`, `DoubleDamezumari` (alias), `DoubleKoSeki` plus `/Discussion`, `ScoringIssuesInSeki`, `SekiInsideTheBulkyFive`, `SekiInTheCorner`, `SekiInTheCornerExample1` (alias), `SekiInTheCornerExample2`, `EyesWinSemeais`, `EyesWinCapturingRaces` (alias), `SemiEyesWinSemeais` plus `/Discussion`, `FalseEyeLife`, `TerritoryScoringVersusAreaScoring` (alias), `EquivalenceScoring`, `DameUnderAreaScoring`, `SenteSeki`, `GoteSeki`, `SekiExamples` and `SekiExample1`–`4`, `WalkieTalkieEightInTheCorner`, `AlmostAlmostFill`, `EyeLibertiesIfAlmostAlmostFilled`, `SubtlePointAboutApproachMoves`, `DoubleApproachMove` (joseki alias), `BigEyeLibertiesExample1`–`3`, `BigEyeLiberties/Discussion`, `StraightFourBentFourTwistedFourComments`, `CapturingRaceExamples`, `CapturingRace/Discussion`, `AreaScoring`, `TerritoryScoring`, `ChineseScoring`, `JapaneseScoring`, `JapaneseScoringSpecialRulings`, `GroupTax`, `StoneScoring`, `InsideLiberties`, `OutsideLiberty` (alias), `NeutralPoint` (alias), `Dame`, `Damezumari` (alias), `PassAlive`, `UnconditionalLife`, `TopologicalLife`, `FalseEye`, `TwoHeadedDragon/Discussion`, `ApproachMove/Discussion`, `EyesThatLoseLibertiesExample1`, `BensonsAlgorithm/Discussion`, `PermanentSeki`, `SeeingATemporarySeki`, `SekiUnambiguousDefinitionDiscussion`, `ColorblindSuperko` plus `/solution`, `PositionalVsSituationalSuperko`, `BentFourInTheCornerExercises` Solutions 1–4. Humour / catalogue pages read and not folded as formulas: `GroupScoring`, `SchrodingersSeki`, `GetStrongAtSemeai`, `GlobalSeki`.

### Pathological seki: Black `a` then White `b` loses the capturing race

- **Page:** [APathologicalSeki](https://senseis.xmp.net/?APathologicalSeki); SGF `04a9910b9392c0df838ae0fde024c1dc`
- **Claim:** Newman’s diagram is labelled **Twisted, huh?** Black to play. Label `a` is `ih`. If Black plays `a`, White answers `b` and Black loses the capturing race. Newman treats the shape as a way to build seki-like positions with arbitrarily many shared liberties. Dansc’s continuation diagram plays a longer sequence that ends as an ordinary seki. Newman’s later diagram has White reduce the weaker Black group instead; Bill says that line still loses sente.
- **Why checkable:** Load the setup SGF, confirm `PL[B]` and label `a` at `ih`. Play Black `ih` and the printed White reply, then count the capturing-race liberties named on the page.
- **Notes:** The page is an unfinished construction note, not a settled SL status table. The checkable sentence is the `a`/`b` capturing-race loss.

### A seki is not damezumari; giving one extra liberty can leave seki or turn it into a race

- **Page:** [CanASekiHaveDamezumari](https://senseis.xmp.net/?CanASekiHaveDamezumari); SGFs `0e0b3177887b0483b026e54f745b7b65`, `8852596aa3185457df7b830edd188e7e`, `3beaf0ffe9bf703bc90afafe89f15d18`, `4e17efa843790e2279be44b67f2b36cf`
- **Claim:** First diagram: seki, because Black cannot approach the circled point without shortage / atari. If Black had an outside liberty, the two White stones could be captured. Bill: seki itself is not a shortage problem; shortage appears only if one side tries to capture. Later diagrams: adding a liberty to both sides can leave seki; adding only Black a liberty can still leave seki; one extra Black **outside** liberty lets Black win the semeai by playing first. Losing that race is described as White losing the semeai, not as White having damezumari.
- **Why checkable:** On the first SGF, confirm the circled approach is self-atari for Black. On the “give just me a liberty” SGF, add the printed Black liberty and check whether the race is still seki or a sente win.
- **Notes:** `DoubleDamezumari` is only an alias of `DoubleShortageOfLiberties`, already folded in Batch 1. Alias pages add no new count.

### Double-ko seki: taking `a` is answered at `b`; Japanese seki scores no points

- **Page:** [DoubleKoSeki](https://senseis.xmp.net/?DoubleKoSeki) and `/Discussion`
- **Claim:** In the printed double-ko seki, if Black takes at `a` White takes at `b`, and vice versa. The first player to take cannot continue locally. Under Japanese rules this seki, like all seki, gives no points to either player. The same shape supplies an unlimited number of unremovable ko threats, which the page cites as a reason some rulesets want superko. The discussion page adds no new count; it only argues for keeping the redundant page.
- **Why checkable:** Play the two ko takes in either order. Confirm the first taker has no local continuation. Confirm the Japanese scoring sentence.
- **Notes:** Batch 1 already recorded that double-ko seki is not a ko threat under superko. This page is the dedicated statement of the `a`/`b` cycle and the Japanese zero score.

### ScoringIssuesInSeki is an index of the seven seki-with-eyes questions plus odd-eyed seki

- **Page:** [ScoringIssuesInSeki](https://senseis.xmp.net/?ScoringIssuesInSeki)
- **Claim:** The page body is a list: Seki with eyes question 1 through 7, then Odd eyed seki. It prints no extra scoring formula. Path neighbours are `Hanezeki` and `OddEyedSeki`.
- **Why checkable:** Read the eight listed titles. Confirm there is no independent numeric claim.
- **Notes:** Questions 1–7 were already used as Worker L fixtures. This index does not settle those red tests.

### Seki inside the bulky five: Black first can make seki; White first kills

- **Page:** [SekiInsideTheBulkyFive](https://senseis.xmp.net/?SekiInsideTheBulkyFive); SGF `df16d400d6455c0b0908b94571a92bd0`
- **Claim:** The shape is a seki that the page itself calls unlikely in a real game. Black to live. Black’s first connecting play is already assumed. If White later plays first at the vital point and Black is not already connected, Black dies. If White plays the other interior point, the next diagram is a different seki. Black can throw in to start a bad ko; if that ko would profit Black, White can play to make the other seki. Charles found a 1936 Hashimoto–Iwamoto near-miss in which preventing the seki might have cost one point of teire.
- **Why checkable:** Load the seki SGF. Confirm the circled Black stones. Play White first at the vital point on the unconnected shape and confirm Black’s death sentence.
- **Notes:** This is a named seki type already listed in the Batch 1 method line; the vital-point / White-first death split was not previously written down from this page.

### Seki in the corner example 2 is Japanese seki and one Chinese/Ing point for Black

- **Page:** [SekiInTheCorner](https://senseis.xmp.net/?SekiInTheCorner), [SekiInTheCornerExample2](https://senseis.xmp.net/?SekiInTheCornerExample2); SGF `f1aa61591e7968af7fe7dbef71757c10`
- **Claim:** Example 1 is an alias of `WalkieTalkieEightInTheCorner`. Example 2: under Japanese rules the position is seki, citing the one-false-eye seki example. The page’s test: if neither Black nor White has a useful first move to capture the other, it is seki. Under Chinese and Ing rules Black receives **one** point for the circled empty intersection, plus points for Black stones.
- **Why checkable:** Load the SGF, confirm circle `ac`. Read the Japanese seki sentence and the Chinese/Ing one-point sentence.
- **Notes:** This is the same ruleset split already folded from CountingPointsInSeki, now on a corner fixture with an explicit one-point Chinese/Ing award.

### Walkie-talkie eight in the corner: seki, throw-in ko, or collapse

- **Page:** [WalkieTalkieEightInTheCorner](https://senseis.xmp.net/?WalkieTalkieEightInTheCorner); SGF `8b901656f2a19becfe3778759fb57cc1`
- **Claim:** The eight-point corner shape has a cutting point. White can make seki in the corner. If Black lacks ko threats, seki is the best Black can get. Under Japanese rules the group then counts as **one** point for Black, because the marked White stone is a prisoner. If Black is komaster, Black can start a throw-in ko; either player can make the ko, the other takes first. White’s first play at the marked failure point lets Black make two eyes at either of two named points. A later KGS line: the other White play also makes seki; a third point invites ko.
- **Why checkable:** Load the setup SGF, confirm White to play and circle `bq`. Read the Japanese one-point sentence and the seki / ko / two-eye branches.
- **Notes:** Batch 3 folded walkie-talkie seven. This eight-point corner page is the seki/ko split for the larger shape.

### Almost-almost fill: two remaining inside liberties; L/S table gives dead, alive, or seki

- **Page:** [AlmostAlmostFill](https://senseis.xmp.net/?AlmostAlmostFill); SGF `706ead3b805c728fd5c7b83d4d5d3470`
- **Claim:** Almost-almost fill means all but two inside liberties are filled. Results depend on the large group’s outside liberties (`L0`/`L1`/`L2`), the small group’s killing-shape status (`S0`–`S3`), and who moves first. Outcomes: `R1` large dead / small alive; `R2` large alive / small dead; `R3` both alive in seki. With the large group first: `S0` is always `R1`; `S1` is always `R3`; `S2` is `R1` at `L0` and `R2` otherwise; `S3` is `R3` at `L0` and `R2` otherwise. With the small group first: `S0` always `R1`; `S1` always `R3`; `S2` always `R1`; `S3` is `R3` except `R2` at `L2`. The worked seki-with-threats diagram is seki; `a` and `b` are miai. Black’s threat is worth 6 points; White’s threat is worth 34. Ko is ignored by the table.
- **Why checkable:** Read both 3×3 result tables. On the seki SGF, confirm labels and that playing both `a` and `b` is the `S0` / `R1` kill.
- **Notes:** Batch 2 folded ordinary almost-fill. This page is the two-liberty remainder of that tesuji.

### Almost-almost-filled eye liberties are the triangular sum plus two

- **Page:** [EyeLibertiesIfAlmostAlmostFilled](https://senseis.xmp.net/?EyeLibertiesIfAlmostAlmostFilled)
- **Claim:** If the filling stones form a killing shape that can extend to another killing shape, effective liberties equal the sum of the first N naturals, one per filling stone, plus two for the unfilled spots: `(0)+2=2`, `(0+1)+2=3`, `(0+1+2)+2=5`, `(0+1+2+3)+2=8`, `(0+1+2+3+4)+2=12`.
- **Why checkable:** Add each printed line. Confirm the last value is 12, matching the Batch 1 `6=12` table for a six-stone fill of a larger eye.
- **Notes:** This is Pauli’s capturing-race count, not a physical empty-point count.

### Big-eye examples: 4=5, reduced 5=7, reduced 6=11; discussion explains why 4 is not 6

- **Page:** [BigEyeLibertiesExample1](https://senseis.xmp.net/?BigEyeLibertiesExample1), Example2, Example3, [BigEyeLiberties/Discussion](https://senseis.xmp.net/?BigEyeLiberties/Discussion)
- **Claim:** Example 1: a four-point internal eye is worth five liberties; White with sente captures Black despite Black’s five outside liberties. Example 2: a five-point eye is worth eight, but one Black stone already inside reduces the count to **7**; White with sente still wins against seven Black outside liberties. Example 3: a six-point eye is worth twelve, reduced to **11** by one inside Black stone; White with sente wins against eleven outside liberties. Discussion: after Black’s third throw-in, White’s capturing stone cancels Black’s third stone, so the four-space count is 5, not 3+3=6. Capturing a big eye refreshes liberties to 3; leaving the throw-in leaves 1.
- **Why checkable:** Read each example’s reduced liberty sentence. Add the discussion’s canceling-stone explanation to the 4=5 claim already folded in Batch 1.
- **Notes:** The centre table 4=5 / 5=8 / 6=12 was already in Batch 1. The reduced 7 and 11 counts and the canceling-stone reason were not.

### Straight / bent / twisted four die if both middle points are occupied

- **Page:** [StraightFourBentFourTwistedFourComments](https://senseis.xmp.net/?StraightFourBentFourTwistedFourComments); SGF `38c9f17dd4c6ea39dd00ba3c089d5c5e`
- **Claim:** Straight four, bent four, and twisted four are normally alive because the two middle points are miai. If the opponent already occupies **both** middle points of a completely surrounded four-space, the group is dead, not seki. White cannot play either remaining end without self-atari. If Black plays first, Black ataris, White captures three stones, and the remainder is a three-space eye whose centre Black can fill. External liberties can be filled first, then the same proof applies.
- **Why checkable:** Load the straight-four SGF, confirm both middle points hold Black stones. Play the printed atari / capture / centre fill.
- **Notes:** This is the occupied-vital-point converse of the living four-space rule already in the eye classifier.

### Capturing-race examples: fill shared last; one eye can beat a larger naive count; approach adds a liberty

- **Page:** [CapturingRaceExamples](https://senseis.xmp.net/?CapturingRaceExamples); SGFs `41d653d36024e2ed97266f0c92210ced`, `4b88f43c1bfd05520f7baaf4adb5015e`, `e1fd3dcefb0f4a35e180ec538427baf2`
- **Claim:** Simple race: both groups have five liberties and share fewer than two; equal exclusive liberties, starter wins. Point `a` is shared. Attack exclusive liberties first and shared liberties last; filling `a` first drops the attacker to one fewer liberty. One-eye race: Black’s naive 6 against White’s 5 still loses even with sente. Approach-move race: both sides show three physical liberties, but Black cannot win even with sente, because the approach play gives White one extra liberty.
- **Why checkable:** Count five and five on the first SGF. Play Black at shared `a` first and confirm the liberty drop. Read the one-eye and approach sentences.
- **Notes:** `CapturingRace/Discussion` adds that inside liberties belong to the stronger party in eye-vs-no-eye and big-vs-small, so the weaker side may fill OL or IL in either order; filling IL last remains a good habit.

### Eyes win semeais is a deceptive proverb; semi-eyes is a corner proverb, not a formula

- **Page:** [EyesWinSemeais](https://senseis.xmp.net/?EyesWinSemeais), alias [EyesWinCapturingRaces](https://senseis.xmp.net/?EyesWinCapturingRaces), [SemiEyesWinSemeais](https://senseis.xmp.net/?SemiEyesWinSemeais)
- **Claim:** “Eyes win semeais” is a short translation of *me ari me nashi* and is deceptive; the full rule is the eye-versus-no-eye capturing race. `EyesWinCapturingRaces` is only an alias. Semi-eyes: Byorgey’s corner position is guessed to be seki regardless of who moves. White’s 1-1 “pseudo eye” / “weak eye” is called a semi-eye, yielding the unofficial proverb “Semi Eyes Win Semeais.” Discussion: Gronk says capturing races should be read out, not proverb’d.
- **Why checkable:** Confirm the alias. Read the deceptive-translation sentence and the semi-eye definition.
- **Notes:** Batch 1 already recorded that eyes can lose a race when making the eye removes a liberty. These pages are the proverb and alias statements of that family.

### False-eye life names three different shapes; false eye itself is not an eye

- **Page:** [FalseEyeLife](https://senseis.xmp.net/?FalseEyeLife), [FalseEye](https://senseis.xmp.net/?FalseEye); SGF `7710b00c6275f25e28ae8e87c6b8091f`
- **Claim:** False Eye Life can mean the two-headed dragon, a seki with false eyes, or moonshine life. A false eye looks like an eye and is not one. Edge false eyes usually have at least one opposing diagonal stone; centre false eyes usually have at least two. In the printed group, point `a` is the false eye: the marked Black stone is incompletely connected, and filling exterior `b` and `c` puts two Black stones in atari. Connecting at `a` removes the “eye.” A throw-in is the common way to destroy such an eye.
- **Why checkable:** Read the three-way FalseEyeLife list. On the FalseEye SGF, confirm the circled false eye and the `b`/`c` atari sentence.
- **Notes:** Topology tests already cover the dragon and seki-with-false-eyes diagrams. This batch records the taxonomy page and the ordinary false-eye diagram.

### Equivalence scoring is area scoring counted as territory, including seki eyes

- **Page:** [EquivalenceScoring](https://senseis.xmp.net/?EquivalenceScoring); aliases [TerritoryScoringVersusAreaScoring](https://senseis.xmp.net/?TerritoryScoringVersusAreaScoring)
- **Claim:** AGA and French rules use pass stones: a pass gives one prisoner to the opponent, and White must make the last pass. With those two rules, territory counting **including territory in seki** plus prisoners equals area counting. Handicap: under area scoring Black gives White one point for each handicap stone except the first; under territory counting those extra points are not exchanged. A two-point White seki eye scores two more for White under Chinese counting than under Japanese counting. Ikeda’s rule goes the other way: if White passes first, move half a point from Black to White, making area counting match territory counting **that counts seki territory**. The page knows of no trick that makes area scoring match Japanese territory counting that drops seki eyes. `TerritoryScoringVersusAreaScoring` is only an alias of `TerritoryAndAreaScoring`.
- **Why checkable:** Read the pass-stone / White-last-pass rule and the seki-eye counting sentence. Confirm the alias page has no extra formula.
- **Notes:** Batch 1 folded the no-seki-eye equivalence theorem. This page is the AGA counting procedure and the seki-eye exception.

### Dame under area scoring: odd dame → mover is dame-master; half-point ko is 1⅓

- **Page:** [DameUnderAreaScoring](https://senseis.xmp.net/?DameUnderAreaScoring), [Dame](https://senseis.xmp.net/?Dame)
- **Claim:** Under area scoring a dame is an empty point worth 2 points in gote to whoever plays it. If it is your move and an odd number of dame remain, you are dame-master. In an even game, if the dame-master also plays the first dame, nobody has passed, and there is no seki, territory and area scores differ by one. A half-point ko is worth 1⅓ by miai counting, dame worth 1, so fighting the ko is usually better than filling dame. Last dame: take the ko if ko-master, otherwise the dame. Even dame: the opponent can use dame as ko threats. Odd dame: you can fill the ko and remain dame-master. `Dame` itself has two meanings: a physical liberty, and a neutral point. Territory scoring awards nothing for filled dame; area scoring does award those points. `NeutralPoint` is an alias of `Dame`.
- **Why checkable:** Read the odd/even dame-master rule and the 1⅓ / 1 comparison. Confirm the two Dame meanings and the alias.
- **Notes:** Batch 3 already recorded last-dame `{1|-1}` and odd-dame tedomari. This page is the dame-master induction and the half-point-ko comparison.

### Area score is surrounded empty plus stones; Japanese territory traditionally drops seki empties

- **Page:** [AreaScoring](https://senseis.xmp.net/?AreaScoring), [TerritoryScoring](https://senseis.xmp.net/?TerritoryScoring), [ChineseScoring](https://senseis.xmp.net/?ChineseScoring), [JapaneseScoring](https://senseis.xmp.net/?JapaneseScoring), [JapaneseScoringSpecialRulings](https://senseis.xmp.net/?JapaneseScoringSpecialRulings)
- **Claim:** Area score = empty points only your stones surround + your stones on the board. Used by Chinese, AGA, and Ing. Territory score = territory + prisoners, after dead stones are removed. Japanese and Korean rules use territory scoring. Traditionally empty points in seki are not territory, but Lasker-Maas and Spight territory rules do count them. `ChineseScoring` and `JapaneseScoring` are deprecated redirects. `JapaneseScoringSpecialRulings` is deprecated; Spight writes that Japanese rules no longer require those special L&D rulings.
- **Why checkable:** Read the two score definitions and the seki-empty sentence. Confirm the three deprecated pages add no formula.
- **Notes:** The scoring module already implements the typical area / Japanese-territory split. These pages are the SL definitions behind that split.

### Group tax deducts one point per eye needed for life; stone scoring fills until only two eyes remain

- **Page:** [GroupTax](https://senseis.xmp.net/?GroupTax), [StoneScoring](https://senseis.xmp.net/?StoneScoring), [HistoryOfChineseScoring](https://senseis.xmp.net/?HistoryOfChineseScoring)
- **Claim:** Group tax deducts one point for each eye a living group needs. Traditional stone scoring fills all territory except the two eyes, then counts stones; that equals modern area scoring with a one-point tax per needed eye. Worked stone-scoring game 1: Black 17, White 15, margin 2, matching area 19–17 and territory 5–3. Game 2: stone scoring White wins by 2, while area and territory are jigo, because Black has more groups. Group-tax seki example, Bill’s area-plus-tax count: White 33, Black 27. One-eye seki groups are taxed one each; a no-eye seki group is not taxed for an eye. Ancient territory scoring with group tax is offered as a historical reason Japanese scoring later dropped seki eyes.
- **Why checkable:** Recompute 17−15=2 and the printed area/territory margins. Read Bill’s 33 / 27 tax count.
- **Notes:** The current scorer does not implement group tax or stone scoring. These counts are SL history, not a request to change `scoring.py`.

### Sente seki beats gote seki; permanent seki needs a living surround

- **Page:** [SenteSeki](https://senseis.xmp.net/?SenteSeki), [GoteSeki](https://senseis.xmp.net/?GoteSeki), [PermanentSeki](https://senseis.xmp.net/?PermanentSeki)
- **Claim:** Sente seki is a seki achieved in sente while solving a life-and-death problem; gote seki is the same result in gote. Sente seki is the better problem result. Frame stones on L&D diagrams are conventionally alive. Permanent seki: the surrounding group’s life is not in question, so the inner seki remains regardless of the rest of the board. The page points to False Seki as the contrast.
- **Why checkable:** Read the two definitions and the permanent-seki sentence.
- **Notes:** Notcher pages already used sente/gote seki as result labels. These pages are the term definitions.

### Seki examples 1–4: linked multi-group seki, a 40-point broken seki, AGA one-eye seki point, a one-point seki mistake

- **Page:** [SekiExample1](https://senseis.xmp.net/?SekiExample1) through Example 4
- **Claim:** Example 1 is a large KGS seki. Commentators split it as two linked sekis or three sekis. Suicide of the large Black one-eyed chain would kill Black’s seki stones and leave White everything; Markus says that does not change counting. Example 2: Cho–Seo 1994 lower-right large seki; White later lets Black break it for 40+ points and still wins by 4.5. Example 3: a seki in which only one player has an eye; under AGA White gets the rare seki point for an unshared empty. Example 4: Black’s unnecessary seki-maintaining move cost one prisoner under Japanese rules; Black lost by half a point. White cannot start a ko in the lower right because Black’s reply is a double atari.
- **Why checkable:** Read each example’s result sentence. Confirm Example 3’s AGA unshared-empty point and Example 4’s half-point loss.
- **Notes:** These are game illustrations, not new detector formulas. Example 1 is too large for the current 16-empty API seki crop.

### Inside liberties are shared capturing-race liberties; outside liberties are the exclusive remainder

- **Page:** [InsideLiberties](https://senseis.xmp.net/?InsideLiberties), alias [OutsideLiberty](https://senseis.xmp.net/?OutsideLiberty)
- **Claim:** Inside liberties are the liberties shared by two groups in a capturing race. Aliases: `InsideLiberty`, `MutualInsideLiberty`, `MutualLiberties`, `SharedLiberties`. `OutsideLiberty` is an alias of `OutsideLiberties`.
- **Why checkable:** Read the one-sentence definition and the alias list.
- **Notes:** The liberty extractor already uses this split. The pages add the alias set, not a new count.

### Pass-alive is uncapturable under opponent-only play; unconditional life is ambiguous

- **Page:** [PassAlive](https://senseis.xmp.net/?PassAlive), [UnconditionalLife](https://senseis.xmp.net/?UnconditionalLife), [TopologicalLife](https://senseis.xmp.net/?TopologicalLife), [TwoHeadedDragon/Discussion](https://senseis.xmp.net/?TwoHeadedDragon/Discussion)
- **Claim:** A group is pass-alive if it stays alive when the defender only passes. Jasiek’s Japanese 2003 wording: the opponent has no hypothetical sequence that captures the string while the owner only passes. The printed pass-alive group cannot be captured no matter what White tries. The second printed group is normally alive but can be captured if White plays `a`,`b`,`c`,`d`. Unconditional life means either “alive, not ko-dependent” or “pass-alive”; SL recommends `alive` for the first and `pass-alive` / `absolute life` for the second. Topological life restates Landman’s iff: more than one one-point eye, and each chain reaches more than one of those eyes. The dragon discussion repeats that definition and records disagreement over whether a baby-dragon eye is false.
- **Why checkable:** Read the two pass-alive diagrams’ captions. Confirm the two unconditional-life senses. Confirm the Landman sentence matches Batch 1.
- **Notes:** The API still reports Benson as unavailable. These pages restate why pass-alive is the unambiguous term.

### Eyes that lose liberties: making the eye first can lose a 3–3 race

- **Page:** [EyesThatLoseLibertiesExample1](https://senseis.xmp.net/?EyesThatLoseLibertiesExample1)
- **Claim:** After Black makes an eye, Black has three liberties: two outside and one eye liberty. White also has three liberties, the marked outside points. White to move wins. If Black first takes the outside liberty, Black wins. White can make the symmetric mistake: the forced sequence leaves one eye liberty, Black has two outside liberties and the move, Black wins. If White first takes outside liberties, White wins.
- **Why checkable:** Count 3 and 3 after the eye-making play. Reverse the move order and confirm the winner flips.
- **Notes:** Batch 1 already stated that making an eye can lose a race. This example page is the 3–3 worked count.

### Colourblind superko hashes empty points only; positional superko ignores whose turn it is

- **Page:** [ColorblindSuperko](https://senseis.xmp.net/?ColorblindSuperko), `/solution`, [PositionalVsSituationalSuperko](https://senseis.xmp.net/?PositionalVsSituationalSuperko)
- **Claim:** Colourblind superko: every whole-board pattern of empty points may occur at most once. Fractic’s counterexample shows it is stronger than ordinary superko: a White play that would be legal under ordinary superko is banned. Solution: Black can play a locally idle point so that White cannot later occupy `a`; under area scoring with no komi the printed result is jigo 40–40 if passes do not lift the ban. Under ordinary rules Black cannot stop White at `a` and loses by one. Positional superko: Sending two, returning one can continue forever under area rules without superko, because prisoners have no area value; after the cycle it is White’s move, and positional superko still forbids the repeat. The page’s situational-superko “White is lost” example is disputed: Erik says pass is always legal.
- **Why checkable:** Read the colourblind definition and the 40–40 / lose-by-one split. Read the positional-superko sentence that whose turn it is does not matter.
- **Notes:** The seki detector has no superko or ruleset switch. These pages document rules the detector does not model.

### A shape definition of seki is not enough; search is required

- **Page:** [SekiUnambiguousDefinitionDiscussion](https://senseis.xmp.net/?SekiUnambiguousDefinitionDiscussion); SGFs `fef46e826ffa369dfdfb95bcbc41b84d`, `0db020fc82091e765fd36a1f74aaea64`
- **Claim:** One proposal: two chains live in simple seki if they reach no empty points except the same two mutual liberties. Counterexamples: a 35×35 board filled with small groups in one seki; a printed “Not a seki” diagram. Chris: seki is a property of sequences, not of a shape, so a definition without search is unlikely. The first SGF is the Q3-style one-eye / no-eye / one-eye seki already used in scoring tests.
- **Why checkable:** Read the two-mutual-liberty proposal and the “Not a seki” caption. Confirm the discussion rejects shape-only definitions.
- **Notes:** This supports keeping board search as the seki ground truth. It does not answer Worker L’s ruleset / depth-cutoff questions.

### Bent four in the corner exercises: make the second eye, or kill at the vital point

- **Page:** [BentFourInTheCornerExercises](https://senseis.xmp.net/?BentFourInTheCornerExercises) Solutions 1–4
- **Claim:** Exercise 1, Black to play: the solution makes a solid eye and leaves the marked points miai for the other eye. The other first point is a failure because Black must then fight ko. Exercise 2, Black to play: the solution makes the circled points miai; White cannot start ko because Black can capture. The other first point again gives White an undeserved ko. Exercise 3, White to play: the vital point kills unconditionally. If Black extends, White seals, then almost-fills with bent four at the end of the game; that late kill is ko only if White needed the capture earlier for a surrounding group. Exercise 4, Black to play: the solution makes a certain eye; if White tries to stop the second eye, Black extends along the side until it is safe to cut.
- **Why checkable:** Read each solution’s first-move result and each failure caption.
- **Notes:** The classifier already treats bent four in the corner as ko with fewer than two outside liberties. These exercises are the living / killing move choices around that shape.

### Remaining unread pages after Batch 9

This batch folded the high-value seki, scoring, almost-almost-fill, big-eye example, and proverb pages listed above. Still available if a later pass continues SL rather than tests: `CapturingRaceExercise1`–`30` and solutions, `SekiExample1` full-board SGF reconstruction, `OddEyedSeki`, `Hanezeki`, `DameUnderAreaScoring` example SGFs beyond the dame-master definition, `ColorblindSuperko` starting-position SGF, `MathematicsOfScoring`, `TerritoryAndAreaScoring`, `InsideLiberties/Discussion`, `ShortageOfLiberties/Discussion`, and the live pages named as aliases. Humour pages `GroupScoring`, `SchrodingersSeki`, and `GetStrongAtSemeai` were read and contain no L&D formula. `DoubleApproachMove` is a joseki alias, not the capturing-race approach-move term.

## High-value pages still not fully folded after Batch 9

Batch 9 read the previously unnamed seki / scoring / almost-almost-fill / big-eye-example pages in full. The Batch 8 remainder stays closed. Still available: the capturing-race exercise series, `OddEyedSeki`, `Hanezeki`, `MathematicsOfScoring`, `TerritoryAndAreaScoring`, and the discussion pages named above. The notcher `?` hrefs and `UnderTheStonesProblem12/Attempts` remain unavailable.

## Batch 9 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: 70 dump pages listed in the Batch 9 header
- SGF diagrams consulted: pathological seki 3; damezumari-seki 4; corner seki 1; walkie-talkie eight 2; almost-almost fill 2; capturing-race examples 3; bulky-five seki 1; semi-eye 2; false eye 1; pass-alive 2; occupied four-space 1; seki-definition 2
- Alias-only pages confirmed: `DoubleDamezumari`, `EyesWinCapturingRaces`, `SekiInTheCornerExample1`, `TerritoryScoringVersusAreaScoring`, `OutsideLiberty`, `NeutralPoint`, `Damezumari`, `DoubleApproachMove`, `AlmostFilled`, `AlmostFilling`
- Batches 1–8 prefix sha256 before this append: `c242ed5aa59c33eda0097a56d51bc8874d8c423740b61630934bf8b9869886e1`
- New checkable findings this batch: 26

## Batch 10 — capturing-race exercises and remaining scoring pages

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s seki/extractor questions remain unanswered. Batch 9 named the capturing-race exercise series and the scoring pages `OddEyedSeki`, `Hanezeki`, `MathematicsOfScoring`, and `TerritoryAndAreaScoring` as still available. This batch reads those pages in full from the 2009 dump. Batches 1–9 above are unchanged. This batch adds **20** checkable findings.

Pages read in full: `CapturingRaceExercises`, `CapturingRaceExercise1`–`30` and every surviving Solution / Attempts subpage, `OddEyedSeki`, `Hanezeki` plus `/Discussion`, `MathematicsOfScoring`, `TerritoryAndAreaScoring`, `FourIsFiveAndFiveIsEightAndSixIsTwelve` (alias), `MeAriMeNashi`, `BigEyeWinsSemeai`, `SmallEyeLiberties`, `InsideLiberties/Discussion`. Missing dump pages: Exercise 24 Solution (`?` on the problem page), Exercise 26 Solution (`?`), Exercise 27 (alias of `TsumegoFromGames98Part5`). Exercise 31 is a `?` on the index and has no dump page.

### Capturing-race exercise index lists 1–30; 31 is a `?`

- **Page:** [CapturingRaceExercises](https://senseis.xmp.net/?CapturingRaceExercises)
- **Claim:** The path page lists exercises 1–30. Exercises 15–17 are marked GP. Exercise 31 is printed as `31?` with no surviving link. Thumbnails 1–50 is a subpage. The dump has no `CapturingRaceExercise31`.
- **Why checkable:** Read the numbered list and the `31?` line. Request the missing Exercise 31 stem in the dump.
- **Notes:** Later exercises without a Solution page are recorded below rather than invented.

### Exercise 1: identical big eyes, White 6 vs Black 5, White wins even after tenuki

- **Page:** [CapturingRaceExercise1](https://senseis.xmp.net/?CapturingRaceExercise1) and `/Solution`
- **Claim:** White to play and kill. Standard big-eye vs big-eye race. After the vital point, both eyes produce 7 liberties. Black then has 5 further liberties; White has 6 external liberties. White must fill the internal liberties and cannot count them. White has more liberties and can even tenuki. If Black plays first the counts are equal and White still captures with sente. White 1 at the failure point gives Black the bigger eye: 15 against 13, White dead.
- **Why checkable:** Read the 7 / 5 / 6 count and the 15 vs 13 failure count.
- **Notes:** This is Hunter type 4/5 arithmetic on a named exercise.

### Exercise 2: Black 13 vs White 13, Black sente kills; White has 12 ko-threats

- **Page:** [CapturingRaceExercise2](https://senseis.xmp.net/?CapturingRaceExercise2) `/Solution`
- **Claim:** After making it a two-big-eye fight, Black has the bigger eye and counts inside liberties: 10 eye liberties + 1 outside + 2 inside = 13. White: 6 outside + 7 eye = 13. Black has sente and kills. White then has 12 ko-threats. Allowing mutual life is the failure line.
- **Why checkable:** Add 10+1+2 and 6+7. Confirm both totals are 13 and the sente-kill sentence.
- **Notes:** Equal counts plus sente is the same threshold as Hunter type 5.

### Exercise 5: Black 10 vs White 11 after giving the eye the shared liberties; Black loses

- **Page:** [CapturingRaceExercise5](https://senseis.xmp.net/?CapturingRaceExercise5) `/Solution`
- **Claim:** Black: 10 outside liberties and 3 shared. White: 12−4 = 8 big-eye liberties and 3 shared. In an eye-versus-no-eye race the eye gets the shared liberties, so the tally is Black 10 to White 11. Black loses in all cases.
- **Why checkable:** Compute 12−4=8 and 8+3=11. Confirm Black 10 vs White 11.
- **Notes:** The 12−4 reduction is the nakade / already-filled correction.

### Exercise 6: corner six-point eye is not a big eye; after capture White has 4 liberties, Black 5

- **Page:** [CapturingRaceExercise6](https://senseis.xmp.net/?CapturingRaceExercise6) `/Solution`
- **Claim:** Occupying the 1-2 point would give White a real five-point big eye with eight liberties, and White would win. In the correct line White has a six-point eye that is not big in the corner. After capturing five stones the eyespace has **4** liberties, not 8. Black has five liberties. Eye against no eye: no seki. White is dead.
- **Why checkable:** Read the 4-versus-5 count and the “big eyes can be small in the corner” sentence.
- **Notes:** Matches the Batch 1 corner liberty correction.

### Exercise 7: White’s liberties are the game `{−1 || −3 | −∞}`

- **Page:** [CapturingRaceExercise7](https://senseis.xmp.net/?CapturingRaceExercise7) `/Solution`
- **Claim:** White’s tesuji delays Black’s approach at `a`; shortage then stops Black playing `a`. If Black plays first, White has one liberty left. If White plays first, White threatens to capture two stones and live, so Black must reply; White then has three liberties. As a combinatorial game White’s liberties are `{ -1 || -3 | -infinity }`. That is not a number: White has a two-liberty sente with liberty count −3. Black’s reverse sente gains 2 liberties instead of the usual 1.
- **Why checkable:** Read the one-liberty / three-liberty split and the printed game value.
- **Notes:** This is a CGT liberty count, not a physical dame count.

### Exercise 9: both sides 13 liberties; Black 2 wins; White keeps 13 huge ko-threats

- **Page:** [CapturingRaceExercise9](https://senseis.xmp.net/?CapturingRaceExercise9) `/Solution`
- **Claim:** Eye-versus-eye race with two big eyes. After White 1 both groups have 13 liberties. Black has 10 liberties inside the big eye and, having the bigger eye, counts the 3 inside liberties. White has 7 eye liberties and 6 outside liberties. White 1 is sente. Black 2 wins the race. White then has 13 huge ko-threats. Black 1 making two eyes is the slow “win a won game” move.
- **Why checkable:** Add 10+3 and 7+6. Confirm both equal 13 and Black 2 wins.
- **Notes:** Same equal-count sente kill as Exercise 2.

### Exercise 11 is unsettled: whoever plays first wins; `a` is a hidden Black liberty

- **Page:** [CapturingRaceExercise11](https://senseis.xmp.net/?CapturingRaceExercise11) `/Solution`
- **Claim:** Qi first wrote “White wins the race.” ChrisSchack: status implies either player might move first. Dieter: if White goes first it becomes two blind groups and White has one extra outside liberty, so White captures Black. If Black goes first, Black wins the liberty race. Bill: `a` is a liberty for Black, because a White stone there would let White escape or capture.
- **Why checkable:** Read the White-first / Black-first split and the hidden-liberty sentence.
- **Notes:** A detector that ignores sente will disagree with this exercise.

### Exercise 13: corner square four has 3 inside liberties, not 5; White wins that failure line

- **Page:** [CapturingRaceExercise13](https://senseis.xmp.net/?CapturingRaceExercise13) `/Solution`
- **Claim:** The key move threatens life in the corner and forces a reply; an extra approach is then needed, giving Black time to capture White’s outside stones. Filling inside first leaves Black a 3-space eye. One failure makes a square four that does **not** have five inside liberties, because big eyes can be small in the corner; it has only **three** inside liberties, so White wins the race.
- **Why checkable:** Read the three-inside-liberty sentence and the corner-small correction.
- **Notes:** Same corner square-four EL=3 fact already tested in `test_board_liberties.py`.

### Exercise 20: Part I White 6 vs Black 5; Part II Black 6 vs White 5, White dead

- **Page:** [CapturingRaceExercise20](https://senseis.xmp.net/?CapturingRaceExercise20) `/Solution`
- **Claim:** Part I: if White plays the liberty-reducing point, the count is 10 to 6 and White dies in gote. The solution play makes it 5 liberties to 6, so White is one liberty ahead. Part II: with the extra stone, Black first wins. White first still cannot make ko after Black’s reply. White is dead: Black 6 liberties, White 5.
- **Why checkable:** Read the 10/6, 5/6, and 6/5 counts.
- **Notes:** The two parts are the same race with one extra Black stone.

### Exercise 21 ends as a loose ladder, 3 liberties to 2, Black wins

- **Page:** [CapturingRaceExercise21](https://senseis.xmp.net/?CapturingRaceExercise21) `/Solution`
- **Claim:** The vulgar-looking first move is the solution. After the printed atari / connect sequence the result is a loose ladder. It is three liberties to two, so Black wins the capturing race.
- **Why checkable:** Read the 3-to-2 sentence.
- **Notes:** The dump also has a `/Failure` subpage.

### Exercise 25: filling from the wrong side leaves White in double shortage

- **Page:** [CapturingRaceExercise25](https://senseis.xmp.net/?CapturingRaceExercise25) `/Solution`
- **Claim:** The solution fills liberties from one named side. The other fill removes one Black liberty, but after the reply White is caught by **double shortage of liberties** and cannot approach at either `a` or `b`. In the actual game Black’s play resulted in ko.
- **Why checkable:** Read the double-shortage sentence and the two blocked approach points.
- **Notes:** Batch 1 already defined double shortage. This exercise is a worked instance.

### Exercises 24, 26, 27: missing solutions or alias; Attempts give only partial status

- **Page:** Exercises 24, 26, 27 and surviving Attempts
- **Claim:** Exercise 24 is Black to play; Solution is `?`; Attempts discuss a ko and a tesuji but do not print a settled unconditional solution. Exercise 26 asks the status of a middle capturing race with hint *me ari me nashi*; Solution is `?`. Attempts: Black to play wins the race; White to play wins the race, and Black’s atari at `a` is auto-atari. Exercise 27 is an alias of `TsumegoFromGames98Part5`.
- **Why checkable:** Confirm the two `?` solution links and the Exercise 27 alias. Read the Exercise 26 Attempts sente split.
- **Notes:** Do not invent a solution page the dump does not have.

### Remaining exercises 3, 4, 8, 10, 12, 14–19, 22, 23, 28–30: result sentences without a full liberty table

- **Page:** the corresponding Solution pages
- **Claim:** Exercise 3: the solution captures Black cleanly without ko; one atari failure starts approach ko; a throw-in failure is seki or direct ko. Exercise 4: Black can capture White; failing to prevent White 2 yields seki or ko. Exercise 8: the two marked White stones are dead; the eye-versus-no-eye group kills. Exercise 10: White’s better line leaves Black dead on the left and right; it is not seki. Exercise 12: a shape move then snapback. Exercise 14: throw-in then make an eye; the eye wins; wrong order makes seki. Exercise 15 solution is only “Black 5 at marked stone.” Exercise 16: White cannot approach; looks dead; seki if the outer groups are alive. Exercise 18: direct ko, Black must make the first ko-threat. Exercise 19: Black dies. Exercise 22 solution page only confirms a diagram. Exercise 23: key point; shortage or snapback. Exercise 28: double ko saves the White stones. Exercise 29: Black first wins; White first takes the corner unconditionally. Exercise 30: filling dame missed a liberty; Xie won the race by one liberty and Yashiro resigned.
- **Why checkable:** Read each solution’s result sentence.
- **Notes:** These pages are problem solutions, not new Hunter formulas. Several are diagram-only.

### Odd-eyed seki: five circled points decide; Japanese drops them, area/territory-not-special keep them

- **Page:** [OddEyedSeki](https://senseis.xmp.net/?OddEyedSeki)
- **Claim:** In a seki with unequal enclosed points, the score depends on whether eyes in seki are special, not on the area-versus-territory choice itself. Japanese and Korean rules do not count those eyes as ordinary points. AGA, Chinese, French, and New Zealand rules have no such exception. Worked seki: White encloses six points, Black one; `x` is neutral; no komi or prisoners. If seki points are not special: area Black 39.5 / White 41.5, White wins by 2; territory Black 11 / White 13, White wins by 2. If seki points are special (Japanese): Black 10 / White 7, Black wins by 3. Pass stones are AGA, not Japanese. Karl: White can fill some of the `o` points, so this may not be a true unfillable odd-eyed seki.
- **Why checkable:** Read the three score rows: 39.5/41.5, 11/13, and 10/7.
- **Notes:** The scoring module’s `seki_eyes` flag is the caller-supplied version of this split.

### Hanezeki: both sides have a string in atari; whoever starts the race loses it

- **Page:** [Hanezeki](https://senseis.xmp.net/?Hanezeki); alias `HaneSeki`
- **Claim:** Both sides have a string in atari, but capturing starts a race the other side can win, so best play is to leave it: seki. Black capturing first is answered by snapback. Black reducing liberties instead loses 3 to 2. White capturing first lets Black place; White’s capture of three Black stones makes White’s big eye small. White’s approach line loses 2 to 1. If White tenukis, Black can still win by one move. The first player to start the race loses it. Earliest known example: Zheng Li in *Xuanxuan Qijing*, 1347. The term is also written haneseki / hane seki; itazeki is a mistaken name.
- **Why checkable:** Read the 3-to-2 and 2-to-1 counts and the “starter loses” conclusion.
- **Notes:** `HaneSeki` in Batch 9 was only the alias page. This is the main article.

### Mathematics of scoring: `Sc − Sj = P + H + (Wz − Bz)`

- **Page:** [MathematicsOfScoring](https://senseis.xmp.net/?MathematicsOfScoring)
- **Claim:** Board accounting: `(Wt+Ws)+(Bt+Bs)+Nt = S*S`. Japanese score `Sj = (Bt−Bp)−(Wt−Wp)−K`. Area score `Sc = (Bt+Bs)−(Wt+Ws)−K`. The difference is `Sc − Sj = P + H + (Wz − Bz)`, where `P=1` if Black passed last, `H` is handicap stones except the first. Even game, White last, one pass each: `Sc = Sj`. Black last: `Sc = Sj + 1`. Handicap `n+1` with White last: `Sc = Sj + n`. Extra passes shift the gap by the excess pass count. AGA forces `P=0`, uses pass stones, and subtracts `H` under area counting so territory-style and area-style AGA counts match.
- **Why checkable:** Recompute `Sc − Sj = P + H + (Wz − Bz)` from the printed expansion. Plug in `H=0, P=0` and `H=0, P=1`.
- **Notes:** Batch 1 folded the three-hypothesis equivalence theorem. This page is the general gap formula, including handicap and extra passes.

### Territory vs area: dame worth 0 vs 1; territory is sharper by one-point margins

- **Page:** [TerritoryAndAreaScoring](https://senseis.xmp.net/?TerritoryAndAreaScoring)
- **Claim:** The two systems are equivalent under no handicap, no seki-with-eyes, and no plays after passes. Territory: dame are worth nothing; playing in own territory reduces the score. Area: a dame is worth a point; playing in own territory does not change the score. Filling own territory before dame are gone still loses a dame to the opponent. Area scores on 19×19 with no seki differ by an odd number, hence usually by multiples of two; territory scores can differ by one. Territory is therefore sharper. Prisoners need not be kept under area scoring, which can obscure positional judgment.
- **Why checkable:** Read the dame 0-versus-1 contrast and the odd-area-margin sentence.
- **Notes:** The scoring module already implements dame as non-scoring under both rulesets; under area the point appears only after a stone is played there.

### Four-is-five proverb is an alias; me-ari-me-nashi is eye vs no eye; small eyes have 2 and 3 liberties

- **Page:** [FourIsFiveAndFiveIsEightAndSixIsTwelve](https://senseis.xmp.net/?FourIsFiveAndFiveIsEightAndSixIsTwelve), [MeAriMeNashi](https://senseis.xmp.net/?MeAriMeNashi), [SmallEyeLiberties](https://senseis.xmp.net/?SmallEyeLiberties), [BigEyeWinsSemeai](https://senseis.xmp.net/?BigEyeWinsSemeai)
- **Claim:** The four-is-five proverb page is an alias of `BigEyeLiberties`. Me-ari-me-nashi is the Japanese name for a race in which one side has an eye and the other does not; the eye usually wins. A two-space eye has 2 liberties; a three-space eye has 3. Big Eye Wins Semeai: a big eye gets extra liberties and the shared dame. In the printed “Seki?” diagram both groups have an eye and all liberties are internal, but Black is dead because White’s big eye wins no matter who starts. Giving one shared dame still leaves Black dead, because that dame is a liberty for the big eye.
- **Why checkable:** Confirm the alias. Read the 2- and 3-liberty small-eye counts. Read the “Black is dead” / shared-dame sentences.
- **Notes:** Batch 1 already folded the big-eye table. These pages are the proverb, alias, and small-eye base cases.

### InsideLiberties/Discussion asks what “group” means when empties between the groups are not physically shared

- **Page:** [InsideLiberties/Discussion](https://senseis.xmp.net/?InsideLiberties/Discussion)
- **Claim:** Jasiek’s only comment: what is a “group” here, and what if there are intersections between the two groups that are not physically shared? The discussion prints no answer and no new count.
- **Why checkable:** Read the two questions. Confirm there is no reply on the dump page.
- **Notes:** The extractor currently treats physically shared empty points as inside liberties.

### Remaining unread pages after Batch 10

This batch folded the capturing-race exercise series and the scoring pages named after Batch 9. Still available: `CapturingRaceExercise31` (index `?`), Exercise 24 and 26 Solution pages (`?`), `TsumegoFromGames98Part5`, `MaximumUnfillablePointsInSekiQuestion`, `RecognizingAnEye`, `RealEye`, `TwoEyeFormation`, `KillingShapes` re-read, `ShortageOfLiberties` re-read, and `LifeAndDeath` overview. Humour was not in this batch.

## High-value pages still not fully folded after Batch 10

Batch 10 read CapturingRaceExercise 1–30 and the scoring pages `OddEyedSeki`, `Hanezeki`, `MathematicsOfScoring`, and `TerritoryAndAreaScoring`. Still available: Exercise 31 (`?`), missing Solution pages for 24 and 26, `MaximumUnfillablePointsInSekiQuestion`, and the eye-recognition pages named above.

## Batch 10 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: exercise index, exercises 1–30, surviving solutions/attempts, OddEyedSeki, Hanezeki, Hanezeki/Discussion, MathematicsOfScoring, TerritoryAndAreaScoring, FourIsFive alias, MeAriMeNashi, BigEyeWinsSemeai, SmallEyeLiberties, InsideLiberties/Discussion
- Missing dump pages: Exercise 24 Solution, Exercise 26 Solution, Exercise 31
- Alias pages: Exercise 27 → TsumegoFromGames98Part5; FourIsFive… → BigEyeLiberties; HaneSeki → Hanezeki
- Batches 1–9 prefix sha256 before this append: `672c3a3f1a1161197e27403ae02bd24f6ec2cca444c916ce7acefd71208af10d`
- New checkable findings this batch: 20

## Batch 11 — eye recognition, two-eye formation, and remaining seki questions

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s seki/extractor questions remain unanswered. Batch 10 named `TsumegoFromGames98Part5`, `MaximumUnfillablePointsInSekiQuestion`, `RecognizingAnEye`, `RealEye`, `TwoEyeFormation`, and the Life and Death overview as still available. This batch reads those pages, plus `TwoEyes`, `TwoEyesCanDie`, `SeeingATemporarySeki`, `KoThreatInSekiExample`, and `CuttingSeki`. Batches 1–10 above are unchanged. This batch adds **13** checkable findings.

Pages read in full: `TsumegoFromGames98Part5` plus `/Attempts`, `MaximumUnfillablePointsInSekiQuestion`, `RecognizingAnEye`, `RealEye`, `TwoEyeFormation`, `TwoEyes` plus `/Discussion`, `TwoEyesCanDie`, `SeeingATemporarySeki`, `KoThreatInSekiExample`, `CuttingSeki`, `BigEye`, `EyesCollection`, `LifeAndDeath`. Re-read with no new count beyond Batch 1: `KillingShapes`, `ShortageOfLiberties`, `Nakade`, `EyeVersusNoEyeCapturingRace`, `CountingPointsInSeki`. Missing dump pages: `CapturingRaceExercise31`, `MaximumUnfillablePointsInSeki` (the Question page is the surviving stem).

### Tsumego From Games 98 Part 5 is Exercise 27: the race is ko; Black’s biggest threat is 14 points

- **Page:** [TsumegoFromGames98Part5](https://senseis.xmp.net/?TsumegoFromGames98Part5) and `/Attempts`; alias of [CapturingRaceExercise27](https://senseis.xmp.net/?CapturingRaceExercise27)
- **Claim:** After the printed moves Black creates semedori. White’s continuation is called overly optimistic. Solution on the problem page is `?`. Attempts: Tapir says it is a ko; White ignores any threat and Black profits elsewhere. Herman confirms. Bonus: Black’s biggest threat is at `a`, worth **14** points (6 captured stones, 6 territory, 1 rescued stone, 1 less White territory). That threat was played in the game. End result W+0.5.
- **Why checkable:** Confirm the alias, the `?` solution, the ko sentence, and the 14-point / W+0.5 lines.
- **Notes:** Batch 10 recorded the alias only. This is the surviving problem and Attempts text.

### Maximum unfillable points: a single seki’s dangerous points; one answer claims arbitrarily many

- **Page:** [MaximumUnfillablePointsInSekiQuestion](https://senseis.xmp.net/?MaximumUnfillablePointsInSekiQuestion)
- **Claim:** Karl asks how to maximise points neither player wants to play in a single seki. A no-eye seki may start with more than two shared liberties, but either player can reduce the count to 2 without danger, so he scores that as 2. A **dangerous point** is a liberty such that filling it by either player makes one or more of the second player’s strings alive at the expense of the first. A **single** seki is one where a play at any dangerous point, followed by the reply, leaves every string dead or alive with points. Karl knows a 4-point example on Cutting Seki. Seki Example 1 is not single. Warfreak2: arbitrarily many dangerous points if the board is large enough, by repeating a pattern; by the definition that is a single seki even if it looks like two.
- **Why checkable:** Read the score-of-2 sentence, the dangerous-point and single-seki definitions, the 4-point citation, and the arbitrarily-many reply.
- **Notes:** This is a construction question, not a Hunter formula.

### Cutting seki: two cutting stones can live; one cutting stone is snapback; a corner example has four unfillable points

- **Page:** [CuttingSeki](https://senseis.xmp.net/?CuttingSeki)
- **Claim:** Marked stones are alive in seki if the unmarked stones cannot be captured. A play at either `a` is answered at the other `a`. Longer cutting chains and more inside space can still be seki if neither side can win by making an eye. A single cutting stone is snapback, Black dead. Two stones sometimes still die: nine dead Black stones (two-stage snapback). A 19×19 diagram has all inside stones alive in seki; without the marked White stone the Black stones die because White has an eye in the belly. A corner problem has four points that neither player can fill, unlike ordinary one-eye vs one-eye (one point) or no-eye vs no-eye (two points). Same as RTGProblem2 with colours reversed.
- **Why checkable:** Read the single-stone snapback sentence, the nine-dead-stones sentence, and the four-unfillable-points sentence.
- **Notes:** Batch 1 cited CuttingSeki only for the snapback contrast. The four-point count is the new checkable fact.

### Seeing a temporary seki is a 1999 Takemiya–Lee ending; Bill prefers “false seki”

- **Page:** [SeeingATemporarySeki](https://senseis.xmp.net/?SeeingATemporarySeki)
- **Claim:** The game Takemiya (Black) vs Lee Changho (White), 1999-05-28, Tianjin, ended with White winning by 7.5. The page asks whether the game ended prematurely and whether Black lives in seki. Niklaus: the marked White stones are dead. Charles: leave it as an example of a very temporary seki. Tderz: Temporary Seki is a misleading name for approach-liberty / shortage problems. Bill: he would call it a false seki.
- **Why checkable:** Read the 7.5 result, the “stones are dead” reply, and Bill’s false-seki sentence.
- **Notes:** Batch 1 folded TemporarySeki and FalseSeki. This page is the worked game ending.

### Ko threat in seki example: Black has a long threat plus one more; White has one threat worth over 20

- **Page:** [KoThreatInSekiExample](https://senseis.xmp.net/?KoThreatInSekiExample)
- **Claim:** Black to play can use a long threat of several moves; stopping early is bad for a small ko, and the six-point threat is uninteresting for a large ko. Black neither gains nor loses points on that line. The leftover position has one more threat. White to play has one clear-cut threat worth over 20 points. The position is a double-ko-threat example: White has one large threat, Black two lesser ones. In a small ko White will remove the double threat. Heuristic: remove double threats before first capturing the ko.
- **Why checkable:** Read the Black long-threat / one-more-threat split and the White over-20 sentence.
- **Notes:** This is a ko-threat count, not a seki-life formula.

### Real eye is an eye; a false eye only looks like one

- **Page:** [RealEye](https://senseis.xmp.net/?RealEye); alias `RealEyes`
- **Claim:** A real eye is an eye. A false eye looks like an eye but is not an eye. The word “real” is emphasis, used to distinguish eyes from false eyes.
- **Why checkable:** Read the two definition sentences and confirm the `RealEyes` alias.
- **Notes:** No liberty count. The page is the glossary entry behind RecognizingAnEye.

### Two-eye-formation is exactly two empty intersections adjacent to every string of the formation

- **Page:** [TwoEyeFormation](https://senseis.xmp.net/?TwoEyeFormation)
- **Claim:** A two-eye-formation is one or more same-colour strings and exactly two empty intersections such that each string is adjacent to each of the two intersections, no string is adjacent to another empty intersection, and each of the two intersections is adjacent only to those strings. Example 2 is independently alive but not a two-eye-formation; Black can force one. Example 3 has two Black strings. Jasiek: on a regular board up to four strings are possible; the reader-exercise solution is a four-string formation. Example 4 is not a formation because empty `a` is next to a White stone. Example 5: before the play it is a formation; after the play it is not. Informal “group with two eyes” is usually not a two-eye-formation, though the alive player can force one.
- **Why checkable:** Read the four adjacency conditions, the four-string claim, and the Example 4 / Example 5 failures.
- **Notes:** Landman topological life is the related board test already implemented; this page is the rules-definition.

### Two Eyes: two unremovable liberties; one multi-point eye is not enough

- **Page:** [TwoEyes](https://senseis.xmp.net/?TwoEyes) and `/Discussion`
- **Claim:** A group is in general safe from capture with two eyes. If a group has at least two liberties that cannot be removed, it cannot be killed. White cannot occupy either circled point without the other, so those points are two eyes. A single eye with more than one point does not necessarily make the group alive: separate eyes are required. Jasiek: a group is generally alive if it can make two eyes in response to any threat. Discussion: novices should first learn firm two-eye groups that need no defence; Pauli wants seki included in the life sentence; Bill keeps seki on the Alive page.
- **Why checkable:** Read the unremovable-liberty sentence and the “separate eyes are required” sentence.
- **Notes:** The API already reports Landman life separately from eye-shape kill counts.

### Two Eyes Can Die: two one-point spaces cannot be captured; larger spaces can hold a living invader

- **Page:** [TwoEyesCanDie](https://senseis.xmp.net/?TwoEyesCanDie)
- **Claim:** If an eye is big enough to contain an opponent group with an eye shape, that opponent can kill the two-eyed group. Bill: in the corner diagram White is already dead. Groups with two open spaces can die, but groups with two open spaces of one intersection each cannot. Eratos: two open spaces where every intersection is a liberty of the surrounding group cannot be captured. A later diagram shows a White group with as many as four “eyes” killed by Black 1. Dieter: distinguish eye from eye potential. Bill: status talk assumes local alternating play; a ko can let Black capture White while White wins a two-move approach ko, yet the group may still be called alive, just not unconditionally alive.
- **Why checkable:** Read the one-intersection-cannot-die sentence, the four-eyes-killed sentence, and the unconditionally-alive distinction.
- **Notes:** This is the reason a large enclosed space is not automatically Landman life.

### Recognizing an Eye: surround an empty point and be one chain; the 2/4 diagonal rule is not foolproof

- **Page:** [RecognizingAnEye](https://senseis.xmp.net/?RecognizingAnEye)
- **Claim:** Groups with at least two eyes are alive and cannot be captured. Two conditions: the group surrounds at least one empty point, and the group is a chain. If both hold, the page says the eye is real. Alternative condition 2: corner needs the one diagonal; side needs both diagonals; middle needs three of four diagonals. A more accurate form is that those diagonal points cannot be occupied by White. False-eye examples occupy two of four diagonals. The page names this the 2/4 rule and lists two-headed dragon, seki with false eyes, and formal definitions as exceptions.
- **Why checkable:** Read the two conditions, the 3-of-4 middle rule, and the named exceptions.
- **Notes:** `topology.py` already implements the naive 3-of-4 test and the Instant Eye Tester that catches those exceptions.

### Big eye means at least four spaces and more inside liberties than points

- **Page:** [BigEye](https://senseis.xmp.net/?BigEye); aliases `BigEyes`, `LargeEye`
- **Claim:** In capturing races a big eye is an eye of at least four spaces. A big eye has more liberties inside the eye than the number of points. A big eye has an advantage against a small eye. Big eyes can be small in the corner. Tderz: in the corner with cutting points, big eyes can be not so big.
- **Why checkable:** Read the four-space threshold and the “more liberties than points” sentence.
- **Notes:** Batch 1 folded the liberty table. This page is the definition those tables sit under.

### Eyes Collection and Life and Death are index paths, not new formulas

- **Page:** [EyesCollection](https://senseis.xmp.net/?EyesCollection), [LifeAndDeath](https://senseis.xmp.net/?LifeAndDeath)
- **Claim:** Eyes Collection lists Eye, Two Eyes, Real/False Eye, Small/Big Eye, Eye Liberties, Instant Eye Tester, Seki with false eyes, and related definition pages. Life and Death lists nakade, killing shapes, seki, corner shapes from L groups through bulky eight, bent/twisted four, rectangular six, walkie-talkie seven, gun eight, side-shape proverbs, notchers, and exercise series. Neither page prints a new liberty count.
- **Why checkable:** Read the two indexes and confirm they are link lists.
- **Notes:** Useful as a remainder map. Named corner shapes on the Life and Death path were already mined in earlier batches.

### Re-read of KillingShapes, ShortageOfLiberties, Nakade, EyeVersusNoEye, CountingPointsInSeki adds no new count

- **Page:** those five pages
- **Claim:** KillingShapes still says the Greek cross is the key killing shape and lists straight three through rabbity six. ShortageOfLiberties still defines shortage as damezumari. Nakade still says Black kills three points by playing the vital point. Eye versus No Eye still prints `OL1 + EL1 + IL = OL2` and “seki is not possible.” Counting Points in Seki still says area scoring typically counts seki eyes and territory scoring does not.
- **Why checkable:** Compare each printed formula or definition with Batch 1.
- **Notes:** Recorded so a later pass does not treat these re-reads as unread remainder.

### Remaining unread pages after Batch 11

This batch folded the eye-recognition pages and the seki questions named after Batch 10. Still available: `FormalDefinitionsOfEye` (already folded in Batch 1; a later pass could re-read only if a new claim appears), `TwoEyesCanDie` follow-on discussion if a subpage appears, `KoThreatInSeki` main page if a dump stem exists, `MaximumNumberOfLiveGroups`, `EnclosingSeki`, `FoolsSeki`, `OneStoneAliveInSeki`, and notcher solution pages named after Batch 3. Humour was not in this batch.

## High-value pages still not fully folded after Batch 11

Batch 11 read the eye-recognition pages, Two-Eye-Formation, Tsumego 98 Part 5, Maximum Unfillable Points, Seeing a Temporary Seki, Ko Threat in Seki Example, and Cutting Seki. Still available: `MaximumNumberOfLiveGroups`, `EnclosingSeki`, `FoolsSeki`, `OneStoneAliveInSeki`, and the Batch 3 notcher solution remainder.

## Batch 11 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: TsumegoFromGames98Part5 and Attempts, MaximumUnfillablePointsInSekiQuestion, RecognizingAnEye, RealEye, TwoEyeFormation, TwoEyes, TwoEyes/Discussion, TwoEyesCanDie, SeeingATemporarySeki, KoThreatInSekiExample, CuttingSeki, BigEye, EyesCollection, LifeAndDeath
- Re-read, no new count: KillingShapes, ShortageOfLiberties, Nakade, EyeVersusNoEyeCapturingRace, CountingPointsInSeki
- Missing dump pages: CapturingRaceExercise31, MaximumUnfillablePointsInSeki, KoThreatInSeki
- Batches 1–10 prefix sha256 before this append: `4729e8c767aa1d70f7a016c917f46add3a483c4a01d7bccd8969a0fae69e582e`
- New checkable findings this batch: 13

## Batch 12 — live-group packing, unremovable ko threats, and remaining glossary pages

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s seki/extractor questions remain unanswered. Batch 11 named `MaximumNumberOfLiveGroups` as still available. This batch reads that page plus remaining glossary and discussion pages that earlier remainder lists had not fully folded. Batches 1–11 above are unchanged. This batch adds **12** checkable findings.

Pages read in full: `MaximumNumberOfLiveGroups`, `UnremovableKoThreat`, `UnremovableKoThreats` (alias), `EyeInTheBelly`, `SmallEye`, `AlmostFill`, `LibertyNomenclature`, `SettledAndUnsettled`, `BigEyeSmallEye` (alias), `TemporarySeki/Discussion`, `EyeSpace` plus `/Discussion`, `EyeShape`, `ApproachMove/Discussion`. Re-read with no new count beyond Batch 1: `EnclosingSeki`, `FoolsSeki`, `OneStoneAliveInSeki`, `HalfEye`, `TableOfEyeshapes`, `KillableEyeShapes`, `DeadEyeShapes`, `UnsettledEyeShapes`, `BasicLivingEyeShapes`, `CapturingRaceFormula`, `ApproachMove`, `InsideLiberties`, `TemporarySeki`, `FalseSeki`, `KillableEyeShapesIntroductory`.

### Maximum live groups on 19×19: published constructions run from 28 independently alive to 181 seki strings

- **Page:** [MaximumNumberOfLiveGroups](https://senseis.xmp.net/?MaximumNumberOfLiveGroups)
- **Claim:** Bill Taylor first posted 28 independently alive groups and 60 groups alive in seki. Michael Smith improved the independent count to 29. Tapani Raiko’s point-count argument: corner group at least 8 points, middle 12, border 10 or 11, leading to a maximum of 33. Bass posted 30 then 31 independently alive groups. Taylor later posted 63 groups alive in seki. David Wolfe posted 108 live strings / 104 groups; B.J. said two White groups in that diagram have three liberties, so the strings are not alive. Taylor then posted 128 groups counting orthogonal connections only, or 114 if two bits joined by an eye count as one; Chinese counting of that game is an exact tie, 151 each with 59 neutral. Maiorana posted 132 connected components, or 65 areas if connections through empty intersections are allowed. blubb posted 174 then 181 strings, and asked whether the 181-string pattern is a global seki. Without the live restriction, 0.8×361 is an upper bound; a 276-group pattern is shown; Gunnar Farnebäck says the 19×19 maximum is 277 strings. George Caplan quotes 31 two-eyed, 42 one-eyed, and 129 seki groups from Fearnley; Morten says he is not sure that is correct.
- **Why checkable:** Read each printed record: 28, 29, 33, 31, 63, 108/104, 128/114, 151–151 with 59 neutral, 132/65, 181, 276, 277, and Caplan’s 31/42/129.
- **Notes:** These are construction records, not a proof of the maximum. The page itself says a proof is still wanted.

### Unremovable ko threat cannot be removed without executing the threat; seki is the usual source

- **Page:** [UnremovableKoThreat](https://senseis.xmp.net/?UnremovableKoThreat); aliases `UnremovableKothreats`, `UnremovableThreats`
- **Claim:** An unremovable ko threat cannot be removed without also executing the threat. Such threats typically occur in seki. In the example White has a threat at `a` that Black can never remove, because Black playing `a` is instant capture. Dead groups can contain unremovable threats for unremovable kos. A one-sided variant: Black can play any internal point as a threat that loses nothing, while White cannot threaten anything. If a bent four in the corner happens in another corner, Black would feel cheated under Japanese rules. chewtonic: Black may ignore a White seki play if the ko is worth more than 10 points.
- **Why checkable:** Read the definition, the `a`-point example, the one-sided sentence, and the 10-point sentence.
- **Notes:** Batch 10 folded KoThreatInSekiExample. This is the glossary page those examples sit under.

### Eye in the belly: a potential eye can stop almost-filling; one extra space can turn a won race into seki

- **Page:** [EyeInTheBelly](https://senseis.xmp.net/?EyeInTheBelly); alias `EyeInTheStomach`
- **Claim:** A potential eye at the marked point can affect almost-filling even if it is not a real eye. In the real-eye capturing race Black has already won, and White cannot make seki. With one more space inside, Black can kill by making the eye; after White 1, White lives in seki because Black can no longer almost-fill successfully.
- **Why checkable:** Read the “Black has already won” / “no seki” sentences and the “White lives in seki” sentence after the extra space.
- **Notes:** CuttingSeki cites eye in the belly as the reason an enclosing race can collapse.

### Small eye means one, two, or three spaces and as many liberties as empty points

- **Page:** [SmallEye](https://senseis.xmp.net/?SmallEye); alias `SmallEyes`
- **Claim:** Small eyes are one-space, two-space, and three-space eyes. Unlike a big eye, a small eye provides as many liberties as the number of empty points. Small eyes are at a disadvantage against big eyes in a capturing race.
- **Why checkable:** Read the 1/2/3 list and the “as many liberties as empty points” sentence.
- **Notes:** Batch 10 folded SmallEyeLiberties. This page is the definition.

### Almost fill means leaving one liberty inside the eye shape

- **Page:** [AlmostFill](https://senseis.xmp.net/?AlmostFill); aliases `AlmostFilled`, `AlmostFilling`, `AlmostFills`
- **Claim:** Almost filling an eye shape means leaving one liberty inside the eye shape. Outside liberties need not all be filled. If the enemy eyeshape is almost filled with a killing shape and the group cannot escape, the group is dead. The worked kill uses the farmer’s hat.
- **Why checkable:** Read the one-liberty definition and the farmer’s-hat kill sentence.
- **Notes:** Batch 1 folded the almost-fill concept. This page is the dedicated definition and the alias list.

### Liberty nomenclature: primary liberties are adjacent empties; capture-metric liberties count plays to capture

- **Page:** [LibertyNomenclature](https://senseis.xmp.net/?LibertyNomenclature)
- **Claim:** Primary / physical liberties are empty points adjacent to a chain. Capture-metric liberties count plays in a sequence to capture a group; surviving chains must be specified, because sacrifice is possible. Artificial example: Black’s chain has two primary liberties, White’s chain has three, but White to play can still win by connecting to either two-stone chain. Secondary liberty is close to approach move. False-eye approach moves can be negative secondary liberties.
- **Why checkable:** Read the 2-versus-3 primary counts and the “White to play, White can win” sentence.
- **Notes:** The board extractor currently counts physical liberties. Capture-metric counts are Hunter / approach-move arithmetic.

### Settled and unsettled have two go meanings: decided status, or a group that has come to rest

- **Page:** [SettledAndUnsettled](https://senseis.xmp.net/?SettledAndUnsettled); aliases `Settle`, `Settled`
- **Claim:** Meaning (1): status decided one way or the other; an unsettled group can be killed or made to live by the side playing first. Meaning (2): whether groups have come to rest in terms of eyes, or are still waiting to find them. The opposite of settled in the middle game may be a weak group that can be attacked but not clearly killed.
- **Why checkable:** Read the two numbered meanings.
- **Notes:** The API uses “unsettled” for Hunter / seki outcomes in meaning (1).

### Big Eye - Small Eye is an alias of BigEyeWinsSemeai

- **Page:** [BigEyeSmallEye](https://senseis.xmp.net/?BigEyeSmallEye)
- **Claim:** The page type is Alias and the target is `BigEyeWinsSemeai`.
- **Why checkable:** Confirm the alias target.
- **Notes:** Batch 10 folded BigEyeWinsSemeai. This alias adds no new count.

### TemporarySeki/Discussion preserves the old definition and the objection that the position is not a seki

- **Page:** [TemporarySeki/Discussion](https://senseis.xmp.net/?TemporarySeki/Discussion)
- **Claim:** The old definition: stones are in seki or appear to be, but later the seki is broken, usually because surrounding groups are not alive. Another case: a player gives up seki by auto-atari as a ko threat. Example 1: locally seki, but Black can later capture the White stones. Bill: “What is temporary about it? It’s not a seki at all.” Example 2 from RTG Problem 20: outside Black stones are dead, so the apparent seki was temporary. FHayashi: it is either a seki or it isn’t; “temporary seki” is shortage of liberties for one side.
- **Why checkable:** Read Bill’s “not a seki at all” sentence and the Example 2 dead-outside sentence.
- **Notes:** Batch 1 folded the main TemporarySeki page. This discussion is the older text and the naming dispute.

### Eye space is Landman’s term for the space available to make eyes; eye shape is the empty-point shape

- **Page:** [EyeSpace](https://senseis.xmp.net/?EyeSpace), [EyeShape](https://senseis.xmp.net/?EyeShape)
- **Claim:** Eye space is the space available for a group to make an eye or eyes; Landman coined the term. Tsumego often reduces eye space from the outside by a hane. Eye shape is the shape formed by the empty points of an eye. Named shapes listed: straight three, bent three, straight four, bent four, bent four in the corner, twisted four, squared four, pyramid four, crossed five, bulky five, rabbity six, rectangular six, butterfly seven. Those shapes can be alive, dead, unsettled, or killable with more moves.
- **Why checkable:** Confirm Landman as the coiner. Read the named-shape list.
- **Notes:** The classifier already names those shapes. These pages are the glossary.

### ApproachMove/Discussion: “approach” is the general term; “approach move” is the capturing-race sense

- **Page:** [ApproachMove/Discussion](https://senseis.xmp.net/?ApproachMove/Discussion)
- **Claim:** Sebastian notes that approach and approach move have different definitions. Bill: Approach is the general term covering kakari, tsuke, yose, and approach moves.
- **Why checkable:** Read Bill’s four-item list.
- **Notes:** No new liberty count.

### Re-read of already folded seki and eyeshape pages adds no new count

- **Page:** EnclosingSeki, FoolsSeki, OneStoneAliveInSeki, HalfEye, TableOfEyeshapes, KillableEyeShapes, DeadEyeShapes, UnsettledEyeShapes, BasicLivingEyeShapes, CapturingRaceFormula, ApproachMove, InsideLiberties, TemporarySeki, FalseSeki
- **Claim:** Each page still prints the same definition or table already recorded in Batch 1.
- **Why checkable:** Compare each page with the Batch 1 finding that cites it.
- **Notes:** Recorded so a later pass does not treat these re-reads as unread remainder.

### Remaining unread pages after Batch 12

This batch folded MaximumNumberOfLiveGroups and the remaining glossary / discussion pages named above. Still available: `GlobalSeki`, `DotsGo`, `OddDotsGoOngoingGame`, `SecondaryLiberty`, `Liberty/Discussion`, `EyePotential`, `Futokoro`, notcher solution pages named after Batch 3, and `FormalDefinitionsOfEye` re-read. Humour was not in this batch.

## High-value pages still not fully folded after Batch 12

Batch 12 read MaximumNumberOfLiveGroups, UnremovableKoThreat, EyeInTheBelly, SmallEye, AlmostFill, LibertyNomenclature, and the glossary pages named above. Still available: `GlobalSeki`, `DotsGo`, `SecondaryLiberty`, `EyePotential`, and the Batch 3 notcher solution remainder.

## Batch 12 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: MaximumNumberOfLiveGroups, UnremovableKoThreat, UnremovableKoThreats, EyeInTheBelly, SmallEye, AlmostFill, LibertyNomenclature, SettledAndUnsettled, BigEyeSmallEye, TemporarySeki/Discussion, EyeSpace, EyeSpace/Discussion, EyeShape, ApproachMove/Discussion
- Re-read, no new count: EnclosingSeki, FoolsSeki, OneStoneAliveInSeki, HalfEye, TableOfEyeshapes, KillableEyeShapes, DeadEyeShapes, UnsettledEyeShapes, BasicLivingEyeShapes, CapturingRaceFormula, ApproachMove, InsideLiberties, TemporarySeki, FalseSeki, KillableEyeShapesIntroductory
- Batches 1–11 prefix sha256 before this append: `f254aa76b03db7effd40982b49f7b58845319149851dec162c62c7cf43ad9ac3`
- New checkable findings this batch: 12

## Batch 13 — global seki, secondary liberties, and status glossary

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s seki/extractor questions remain unanswered. Batch 12 named `GlobalSeki`, `DotsGo`, `SecondaryLiberty`, and `EyePotential` as still available. This batch reads those pages plus the status glossary. Batches 1–12 above are unchanged. This batch adds **11** checkable findings.

Pages read in full: `GlobalSeki`, `DotsGo`, `OddDotsGoOngoingGame`, `SecondaryLiberty` plus `/Discussion`, `EyePotential`, `Futokoro`, `Eye`, `FalseEye`, `Alive`, `Dead`, `Unsettled`, `Dame`, `NeutralPoint` (alias). `FormalDefinitionsOfEye`, `Liberty/Discussion`, and `ShortageOfLiberties/Discussion` were left for a later pass because of length.

### Global seki: the 181-string pattern is disputed; original setup is 100 Black vs 81 White

- **Page:** [GlobalSeki](https://senseis.xmp.net/?GlobalSeki)
- **Claim:** The page asks whether a board filled with the 181-string pattern can be globally stable while locally unstable. PurpleHaze: a seki is stable; this position is silly; Black wins by about 40 regardless of whose move. Original suggestion: 100 Black stones and 81 White, all border stones Black. Tas: after fifty moves of the ongoing game there is not yet a kill. rubilia: “global seki” means a whole-board position whose score is better for both players than additional moves; negative global temperature. Appropriate komi might be 100−81=19, or less because of edge weakness. A second 181-string monster: if considered a global seki, komi 0 Japanese / 3 Chinese would make a tie. Sebastian: on that second diagram White can salvage the first Black ring from the centre. Tas: an attempted actual-seki pattern is clearly very unstable.
- **Why checkable:** Read the 100/81 counts, the 40-point guess, the 19 komi guess, and the 0 / 3 tie komi.
- **Notes:** MaximumNumberOfLiveGroups posed the question. This page is the dispute, not a settled seki verdict.

### Dots Go: only odd points are playable at the start; a centre play has 6 liberties

- **Page:** [DotsGo](https://senseis.xmp.net/?DotsGo)
- **Claim:** Dots Go starts from a Dots-and-Boxes setup. Initially only odd points can be played. A single play in the middle gets 6 liberties. White’s attack reduces both stones to 3+2. Side/corner liberty counts: `a` gives 2 liberties to both; Black `b` gives 3, White `b` gives 4; White `c` gives 3, Black `c` gives 4; either player can make 5 liberties at `d`; Black `e` has 6, White `e` has 5; `f` is the reverse. blubb: in 40–45 games he never saw a ko or superko; sekis occur rather frequently; the typical seki is a five-in-a-row eye with three foreign stones in the middle. Bill expected sekis to be rare.
- **Why checkable:** Read the 6-liberty centre sentence, the `a`–`f` counts, and blubb’s 40–45 game / five-in-a-row seki sentences.
- **Notes:** This is a variant, not a Hunter formula. The seki shape is checkable on a Dots Go board.

### Odd Dots Go Ongoing Game starts from the unbalanced 181-string setup

- **Page:** [OddDotsGoOngoingGame](https://senseis.xmp.net/?OddDotsGoOngoingGame)
- **Claim:** The original setup is highly unbalanced and was chosen to maximise the string count, here 181. Abandoning a single stone gives a balanced start; see Dots Go Ongoing Game. Tas: shapes can almost always live here; a web wide enough to prevent escape makes plenty of inside space for eyes; “I don’t think its seki.”
- **Why checkable:** Read the 181 count and Tas’s “not seki” sentence.
- **Notes:** The ongoing-game move list is not a life-and-death formula.

### Secondary liberty: capture can take more plays than adjacent empties; alias CaptureMetricLiberty

- **Page:** [SecondaryLiberty](https://senseis.xmp.net/?SecondaryLiberty) and `/Discussion`; alias `CaptureMetricLiberty`
- **Claim:** Sometimes it takes more plays to capture a chain than its number of adjacent empty points. Dame liberties are also called primary liberties. Approach move is the more common name. Letter A: White to capture needs an approach at the square-marked point, or two plays to fill the circle-marked liberty. Capture-metric liberties are conditional on which chains will be sacrificed and how kos work out. Discussion letter E: 13 primary liberties marked; Black still needs an approach at `a` or `b` to atari White without losing two stones, so White has one extra secondary liberty. Single-secondary example: count `a` as two liberties for White and `b` as one, or the other way round, not both. Charles later doubts a rigorous secondary-liberty concept. Bill: the two counts coincide when a group has no liberties, which is what defines capture.
- **Why checkable:** Read the 13-primary / approach sentence and the `a`=2 / `b`=1 count.
- **Notes:** The board extractor counts primary liberties. Hunter approach-move arithmetic is the capture-metric sense.

### Eye potential is ease of making eyes; Futokoro is the pocket in which to make life

- **Page:** [EyePotential](https://senseis.xmp.net/?EyePotential), [Futokoro](https://senseis.xmp.net/?Futokoro)
- **Claim:** Eye potential is the ease or difficulty a shape has in creating eyes, depending on terrain amount and shape. The trumpet connection is rich in eye potential. Futokoro literally means pocket or purse: the area surrounded or almost surrounded by a group, in which to make life.
- **Why checkable:** Read the two definitions and the trumpet-connection sentence.
- **Notes:** No liberty count.

### Eye is an empty space surrounded by one colour and a temporarily irremovable liberty

- **Page:** [Eye](https://senseis.xmp.net/?Eye)
- **Claim:** Two eyes guarantee life; one eye can be a great advantage in a capturing race. Common understanding: an empty space surrounded by stones of one colour. The function of an eye is that it serves as a temporarily irremovable liberty. Larger surrounded spaces are also called eyes, or more generally eyespace. Beware of a false eye.
- **Why checkable:** Read the surrounded-space sentence and the irremovable-liberty sentence.
- **Notes:** Glossary entry behind RecognizingAnEye.

### False eye: edge needs at least one opposing diagonal; centre needs at least two

- **Page:** [FalseEye](https://senseis.xmp.net/?FalseEye)
- **Claim:** A false eye looks like an eye but is not one. Usually false eyes on the edge suffer from at least one opposing diagonal stone, and those in the centre from at least two. Worked diagram: the false eye is at `a`; if White fills exterior liberties `b` and `c`, the two Black stones are in atari; connecting at `a` makes the “eye” disappear.
- **Why checkable:** Read the one-diagonal / two-diagonal sentence and the `b`/`c` atari sentence.
- **Notes:** Batch 9 folded FalseEyeLife and the FalseEye SGF. This is the glossary page.

### Alive: two eyes, seki, invasion-proof, double ko, dragon-eats-tail, or moonshine life

- **Page:** [Alive](https://senseis.xmp.net/?Alive)
- **Claim:** A group is alive if not all of its strings can currently be captured, or if the ruleset defines the term and it applies during scoring. Ways to live: two eyes; seki; secure enough to survive an invasion; double ko, either double-ko seki or double-ko life; Dragon Eats its Own Tail; moonshine life.
- **Why checkable:** Read the two alive definitions and the six ways-to-live list.
- **Notes:** The API reports Landman life and seki separately; Benson is documented as unavailable.

### Dead: owner cannot live with two eyes, seki, or ko for life; area rules treat remaining stones as alive

- **Page:** [Dead](https://senseis.xmp.net/?Dead)
- **Claim:** Informally, a group is dead when its owner cannot, playing first with correct play, make it live with two eyes or in seki or make a ko for life. Chinese rules: stones both players agree could inevitably be captured are dead. Ing: stones that can be removed are dead. Japanese rules determine life and death by hypothetical play with a special ko rule. Plain area-scoring rulesets such as Tromp-Taylor do not need life-and-death definitions: all stones on the board at the end of play are alive. Status of a group is alive, unsettled, or dead.
- **Why checkable:** Read the informal definition, the three ruleset sentences, and the Tromp-Taylor sentence.
- **Notes:** Scoring assumes dead stones already removed.

### Unsettled: status depends on who plays first, or a weak middle-game group

- **Page:** [Unsettled](https://senseis.xmp.net/?Unsettled); alias `UnsettledStatus`
- **Claim:** In life and death, a group is unsettled when its status depends on who plays first. In the middle game, unsettled means weak and lacking eyeshape. Worked L&D shape: Black `a` lives, White `a` kills. Another shape: White first lives in straight four because `a` and `b` are miai; Black first kills White.
- **Why checkable:** Read the two meanings and the two worked shapes.
- **Notes:** Matches SettledAndUnsettled from Batch 12.

### Dame has two meanings: liberty, and neutral point; NeutralPoint is an alias

- **Page:** [Dame](https://senseis.xmp.net/?Dame); [NeutralPoint](https://senseis.xmp.net/?NeutralPoint) is an alias of Dame
- **Claim:** Meaning 1: an empty point adjacent to a stone, a basic liberty. Meaning 2: a neutral point or area between the two sides. In the endgame, remaining neutral points are filled by alternation (`dame wo tsumeru`). In the opening, dame can mean a low-priority area.
- **Why checkable:** Read the two numbered meanings and confirm the NeutralPoint alias.
- **Notes:** Batch 9 folded DameUnderAreaScoring. Scoring treats dame as non-scoring under both rulesets.

### Remaining unread pages after Batch 13

This batch folded GlobalSeki, DotsGo, SecondaryLiberty, EyePotential, and the status glossary. Still available: `FormalDefinitionsOfEye` re-read, `Liberty/Discussion`, `ShortageOfLiberties/Discussion`, `DotsGoOngoingGame`, `DotsGoOngoingGame2`, `FalseEye/Discussion`, `Ko`, `KoThreat`, notcher solution pages named after Batch 3. Humour was not in this batch.

## High-value pages still not fully folded after Batch 13

Batch 13 read GlobalSeki, DotsGo, OddDotsGoOngoingGame, SecondaryLiberty, EyePotential, Futokoro, and the Alive/Dead/Unsettled/Dame glossary. Still available: `FormalDefinitionsOfEye` re-read, `Liberty/Discussion`, `ShortageOfLiberties/Discussion`, the two balanced Dots Go ongoing games, and the Batch 3 notcher solution remainder.

## Batch 13 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: GlobalSeki, DotsGo, OddDotsGoOngoingGame, SecondaryLiberty, SecondaryLiberty/Discussion, EyePotential, Futokoro, Eye, FalseEye, Alive, Dead, Unsettled, Dame, NeutralPoint
- Alias pages: NeutralPoint → Dame; CaptureMetricLiberty → SecondaryLiberty; UnsettledStatus → Unsettled
- Batches 1–12 prefix sha256 before this append: `962ff961ee022b7d593ef842987f16760bc927599feb2168fb33f97dbb9483e3`
- New checkable findings this batch: 11

## Batch 14 — liberty discussion, shortage discussion, and FormalDefinitions re-read

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 5. No Round 6 heading and no `NEW_ASSIGNMENT` exist. Worker L’s seki/extractor questions remain unanswered. Batch 13 left `Liberty/Discussion`, `ShortageOfLiberties/Discussion`, and a `FormalDefinitionsOfEye` re-read. This batch reads those pages. Batches 1–13 above are unchanged. This batch adds **3** checkable findings.

Pages read in full: `Liberty/Discussion`, `ShortageOfLiberties/Discussion`. Re-read: `FormalDefinitionsOfEye` (Batch 1 already folded the Landman iff and the status ladder).

### Liberty/Discussion: capture-metric liberties are moves to capture; secondary liberties are not trivially computable

- **Page:** [Liberty/Discussion](https://senseis.xmp.net/?Liberty/Discussion)
- **Claim:** Charles: sense 1 is a cardinality of adjacent intersections of a chain; sense 2 is a metric in time units until capture. In some cases sense 2 is sense 1 with multiplicities, which is when secondary liberties make sense. A false-eye liberty can be −1 when the opponent forces a sente fill. HolIgor: White’s group has two liberties but three tempi to capture; White to play wins; Black to play can form three liberties but four tempi because White cannot attack from the corner. Hunter: physical liberties plus approach moves give the liberty count, which is how many moves it takes to capture. Bill: the dame count is the minimum number of moves needed to capture. Charles: secondary liberties are a working concept, not trivially computable.
- **Why checkable:** Read the two-liberties / three-tempi sentence and Hunter’s physical-plus-approach sentence.
- **Notes:** The board extractor counts sense 1. Hunter / approach-move arithmetic is sense 2.

### ShortageOfLiberties/Discussion: short of liberties is not the same as a shortage; seki is not a shortage example

- **Page:** [ShortageOfLiberties/Discussion](https://senseis.xmp.net/?ShortageOfLiberties/Discussion)
- **Claim:** Bill: being short of liberties for a purpose is not the same as having a shortage of liberties; a shortage is a problem. Seki is not a problem per se, so listing seki as a shortage example is wrong. Saying: shortage of liberties (damezumari) is worse than constipation (funzumari). Sebastian: two meanings — tactical constraint, or fewer tactical liberties than empty points. Charles changed the bamboo-joint title to “the bamboo joint may be short of liberties.” Bill does not treat shortage of liberties as a translation of damezumari, because liberty is not a translation of dame. unkx80: Chinese 气紧 / 不入气 usually apply when the affected group currently has only two liberties.
- **Why checkable:** Read Bill’s seki objection, the constipation saying, and the “may be short” title change.
- **Notes:** Batch 1 defined shortage. This discussion is the naming dispute.

### FormalDefinitionsOfEye re-read: Landman iff unchanged; Jasiek still wants “one-point eye” defined as a single empty intersection

- **Page:** [FormalDefinitionsOfEye](https://senseis.xmp.net/?FormalDefinitionsOfEye)
- **Claim:** Spight quotes Landman: topologically alive iff the chains surround more than one one-point eye and each chain reaches more than one of those eyes. The older “same two eyes” requirement is rejected. Jasiek: “one-point eye” should be defined as a single empty intersection; surround as adjacent to and only adjacent to. A later theorem: a group with two simple eyes cannot be captured as a whole if at least one chain reaches both eyes.
- **Why checkable:** Read the Landman iff, Jasiek’s single-empty-intersection gloss, and the two-simple-eyes theorem.
- **Notes:** Batch 1 already recorded the Landman iff and the status ladder. This re-read adds the Jasiek gloss and the simple-eye theorem.

### Remaining unread pages after Batch 14

Still available: `DotsGoOngoingGame`, `DotsGoOngoingGame2`, `FalseEye/Discussion`, `Ko`, `KoThreat`, `Liberty`, notcher solution pages named after Batch 3. Humour was not in this batch.

## High-value pages still not fully folded after Batch 14

Batch 14 read Liberty/Discussion and ShortageOfLiberties/Discussion and re-read FormalDefinitionsOfEye. Still available: the two balanced Dots Go ongoing games, `Ko`, `KoThreat`, `Liberty`, and the Batch 3 notcher solution remainder.

## Batch 14 sweep stats

- Round check: `NEXT_TASKS.md` still Round 5; no Round 6 / `NEW_ASSIGNMENT`
- HTML pages fully read: Liberty/Discussion, ShortageOfLiberties/Discussion, FormalDefinitionsOfEye re-read
- Batches 1–13 prefix sha256 before this append: `f09c1a9461daca0015ed30f21dd52c3bc68cfcea0d5e5d90d4e7ad167680db04`
- New checkable findings this batch: 3


## Batch 15 — remaining glossary pages, Dots Go games, and diagram checks

`NEXT_TASKS.md` on `origin/grok-honinbo` is Round 6. Round 6 Priority 0a/0b/0c already landed (`d35bebd` / `f7f382e`). No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 14 left `DotsGoOngoingGame`, `DotsGoOngoingGame2`, `FalseEye/Discussion`, `Ko`, `KoThreat`, `Liberty`, and the Batch 3 notcher solution remainder. This batch reads those pages, the Dots Go ongoing-game subpages, and the Liberty / Ko supporting pages those glossary entries point at. Batches 1–14 above are unchanged. This batch adds **16** checkable findings.

Pages read in full: `Liberty`, `LibertyIntroductory`, `LibertyTacticalSense`, `Ko`, `Ko/Discussion`, `KoIntroductory`, `KoRules`, `KoThreat`, `KoThreat/Discussion`, `FalseEye/Discussion`, `FalseEyes` (alias), `DotsGoOngoingGame`, `DotsGoOngoingGame2`, `DotsGoOngoingGame/Move83Discussion`, `DotsGoOngoingGame/Move93Discussion`, `DotsGoOngoingGame/Move94NetVariation`, `DotsGoOngoingGame/GameLosingMove`. Re-read with diagram PNGs: `DotsGo`. Notcher solution remainder: Batch 4 already read all 29 individual solution pages (`113WS` … `322WW`) plus `TwoSpaceNotchersNotFullyConnected`; this pass confirms those stems are already folded.

### Liberty: two senses — adjacent empty, and plays required to capture

- **Page:** [Liberty](https://senseis.xmp.net/?Liberty); aliases `Breath`, `BreathingSpace`, `Breaths`, `Liberties`
- **Claim:** Sense 1 is an empty point adjacent to a stone or chain; in a legal position each chain has at least one such liberty; Japanese *dame*. Sense 2 is a play required to capture; that is the sense in which liberty count measures time to capture. Chinese 气 is as ambiguous as English *liberty*.
- **Why checkable:** Read the two numbered senses and the four aliases.
- **Notes:** `Board.group_and_liberties` counts sense 1. Batch 14 folded Liberty/Discussion.

### Liberty introductory: corner 2, edge 3, centre 4; diagonal contact is not a liberty

- **Page:** [LibertyIntroductory](https://senseis.xmp.net/?LibertyIntroductory)
- **Claim:** A liberty is an empty north/south/east/west point. Diagrams: 2, 3, and 4 liberties. Diagonal adjacency does not give a liberty. One liberty is atari; the stone stays on the board until that last liberty is filled. Zero liberties is capture. A six-liberty chain and a nine-liberty chain are shown. Japanese *dame*; also *freedom* or *breathing space*.
- **Why checkable:** Place one stone in the corner, on the edge, and in the centre of an empty board. Add a diagonal enemy stone and confirm the liberty count is unchanged.
- **Notes:** Covered by `tests/test_board_liberty_capture_ko.py`.

### Liberty tactical sense: dame count is a lower bound; seki has shared dame and no capturing move

- **Page:** [LibertyTacticalSense](https://senseis.xmp.net/?LibertyTacticalSense)
- **Claim:** The opponent must make at least as many moves to capture as the chain has dame. Example 1: 3 vs 3, first player wins. Example 2: both chains look like 2 dame but each needs 3 plays because of an approach / secondary liberty; filling dame first is auto-atari. Big-eye example: Black appears to have 4 liberties but actually has 5, same as White; first player wins. Moves to capture are normally one more than moves to atari, except mutual atari, seki, and approach ko. In the seki diagram the chains share two dame and there are **no** moves to capture; whoever approaches puts himself in atari.
- **Why checkable:** Read the “at least as many moves” sentence, the 3 vs 3 / approach examples, and the seki “no moves to capture” sentence.
- **Notes:** Matches the seki-with-pass model: both sides have fills, those fills lose.

### Ko: one-stone capture-recapture; capture two recapture one is not ko

- **Page:** [Ko](https://senseis.xmp.net/?Ko)
- **Claim:** Without a ko rule, Black captures at `a` and White immediately recaptures at `b`, repeating forever. Ko rule: after a ko take, the opponent may not recapture immediately; a play elsewhere is a ko threat. Kos occur in the centre, on the side, and in the corner. A capture-and-recapture is ko only when **one stone is captured and one stone is recaptured**. Capture two, recapture one is not ko and is not forbidden. Superko forbids any repetition of a previous situation. The Ing ko rule is complicated. Pass is allowed as the “elsewhere” play only at the end of the game.
- **Why checkable:** Play the one-stone cycle and the capture-two recapture-one cycle. Confirm the page’s one-stone restriction.
- **Notes:** `Board.play` currently allows immediate ko recapture. That is recorded in tests as current behaviour, not as an implemented ko rule.

### Ko discussion: Bill rejects a minimal side diagram that White can spoil by oiotoshi

- **Page:** [Ko/Discussion](https://senseis.xmp.net/?Ko/Discussion)
- **Claim:** Dieter: SL ko pages repeat themselves. Ben: beginners need a 9×9 step-by-step example. term100 asks why a side ko diagram was removed. Bill: that diagram is not a good ko example, because if Black captures, White prevents Black from winning the ko by oiotoshi. Adding stones can clarify; a minimal but wrong diagram does beginners a disservice.
- **Why checkable:** Read Bill’s oiotoshi objection to the side diagram.
- **Notes:** The main Ko page still prints side and corner diagrams.

### Ko introductory: the capturing stone ends in atari

- **Page:** [KoIntroductory](https://senseis.xmp.net/?KoIntroductory)
- **Claim:** A ko is a position where a single stone in atari can be captured, but the capturing stone will end in atari as well. Without the ko rule the four-diagram cycle repeats forever. After Black captures, White is prohibited from recapturing on the immediately following turn. The same prohibition applies when White takes first. Marked “works in progress”; the impact-of-a-ko section is empty.
- **Why checkable:** Read the atari-after-capture sentence and the four-diagram cycle.
- **Notes:** Same rule as the main Ko page, shorter.

### Ko rules: basic ko, positional vs situational superko, Ing fighting vs disturbing

- **Page:** [KoRules](https://senseis.xmp.net/?KoRules)
- **Claim:** Basic ko: if the opponent just caught a single stone, it is not allowed to immediately recapture only the stone just played. Triple ko is the famous longer loop. Superko forbids repeating a previous situation: positional superko bans repeating a board position; situational superko bans repeating a board position with the same player to move. Ing forbids the second repeated move of the loop and distinguishes disturbing kos from fighting kos. For ordinary ko all these rules agree. Andre Engels: in many thousands of games he never had a more complicated ko variant; the closest was a triple ko in another game at a small tournament.
- **Why checkable:** Read the PSK / SSK distinction and the Ing fighting/disturbing sentence.
- **Notes:** `detect_seki` still documents that it does not model superko.

### Ko threat: answer-or-resolve sequence; play the smallest effective threat if you will win

- **Page:** [KoThreat](https://senseis.xmp.net/?KoThreat); aliases `Kodate`, `KoThreats`
- **Claim:** A ko threat is a move with a big follow-up, played after the opponent takes the ko. If the opponent answers, you may retake. If the opponent resolves the ko, you follow through and get compensation. Basic sequence: take, threat, answer, retake, … until someone ignores a threat, resolves the ko, and the other player follows up. Size is the potential gain if the threat is ignored. A threat smaller than the ko is sometimes called “not a ko threat.” Before the fight, count threats, create yours, remove the opponent’s, especially local and double threats. During the fight: if you have threats big enough that the opponent should answer, play the smallest one; otherwise play the biggest. Avoid loss-making threats. A threat that is not real is *mukou*. Local threats have absolute priority. Aliases treat *kouzai* / *koudate* as singular or plural.
- **Why checkable:** Read the  (3n)/(3n+1) sequence and the smallest-effective / biggest-remaining rules.
- **Notes:** Batch 12 folded UnremovableKoThreat. This is the main glossary page.

### KoThreat discussion: largest-play-aside-from-the-ko is disputed; profit if ignored matters

- **Page:** [KoThreat/Discussion](https://senseis.xmp.net/?KoThreat/Discussion)
- **Claim:** tderz: a ko threat implies sente only because the opponent loses a move to resolve the ko; the same move need not be sente without the ko. Bill: a ko threat must produce a play that is the largest on the board aside from the ko; later he drops the sente wording. The right beginner question is whether the threat gains something if ignored. tderz: the follow-up is usually, not always, the largest play; local threats can be worth 0 or 1 point and still matter; loss-making threats can be correct in an all-dominating ko. Worked late-yose example: ko value 10, ahead by 3 if the ko is won; answering a 3-point threat can be wrong. Bill’s static counts: value V, number of own threats > V, same for the opponent.
- **Why checkable:** Read Bill’s largest-play sentence, tderz’s “usually” amendment, and the 3-point-threat lesson.
- **Notes:** Strategy dispute, not a liberty formula.

### FalseEye discussion: filling a false eye is not oiotoshi if the stones are already dead

- **Page:** [FalseEye/Discussion](https://senseis.xmp.net/?FalseEye/Discussion)
- **Claim:** Proto: filling the false eye at `a` would be oiotoshi. Bill: no. Robert Pauli: only if the play at `b` is urgent. Bill: oiotoshi is related to connect-and-die. In the original diagram the Black stones are already dead, so connecting does not kill them. In the second diagram the stones are alive and may be captured if Black connects them; that connecting play is oiotoshi.
- **Why checkable:** Read Bill’s “already dead / cannot die” sentence and the second-diagram connect-and-die sentence.
- **Notes:** Batch 13 folded the FalseEye glossary page. `FalseEyes` is an alias of `FalseEye`.

### Dots Go diagram re-read: 13×13 setup; centre 6 liberties confirmed; attack 3+2 not reproduced

- **Page:** [DotsGo](https://senseis.xmp.net/?DotsGo)
- **Claim:** Batch 13 recorded the text counts. The 2009 diagrams are a 13×13 balanced setup: empty when `(row+col)` is even, White on even rows, Black on odd rows; 85 empty, 42 stones each. A centre play connects to two setup stones and has 6 liberties, matching the page. Labelled counts also match: corner `a` gives 2 to both; Black `b` 3, White `b` 4; White `c` 3, Black `c` 4; either player 5 at `d`; Black `e` 6, White `e` 5; `f` is the reverse. White’s reply to a centre play does **not** reproduce “reduced the liberties for both stones to 3+2”: both groups keep 5 liberties and share 2.
- **Why checkable:** Build the 13×13 setup, play the centre, count liberties, then play White on a marked liberty and recount.
- **Notes:** `tests/test_dotsgo_setup_liberties.py` records the matching counts and the 5+5 attack result.

### Dots Go Ongoing Game: Chinese rules; Black 187 vs White 174; territory 41 vs 28

- **Page:** [DotsGoOngoingGame](https://senseis.xmp.net/?DotsGoOngoingGame)
- **Claim:** Balanced setup; Chinese rules. End position moves 151–157: Black 187 zi, White 174 zi. The page says ignoring komi Black wins by 6.5 zi, or 13 moku. 187−174=13, and 187+174=361, so the area margin is 13; the printed 6.5 does not match “ignoring komi.” Prisoners: one each. MrTenuki: territory scoring would be White 28 moku, Black 41 moku. Bill guesses komi 3.5. blubb: initially empty points form a 10×10 rhombus of 181 points, similar to 13×14=182. Alex: 19×19 Dots Go is more like 13×13 regular Go. Warfreak2: a ko is impossible except maybe complicated under-the-stones play. unkx80: many territory-making moves are on the second line.
- **Why checkable:** Read 187 / 174, 28 / 41, the 181 empty-point count, and the one-prisoner sentence.
- **Notes:** 19×19 with empty on even `(row+col)` has 10²+9²=181 empty points, matching blubb.

### Dots Go ongoing-game subpages: move 83 enables a later kill; move 94 does not save three stones; White 100 is the last losing move

- **Page:** [Move83Discussion](https://senseis.xmp.net/?DotsGoOngoingGame/Move83Discussion), [Move93Discussion](https://senseis.xmp.net/?DotsGoOngoingGame/Move93Discussion), [Move94NetVariation](https://senseis.xmp.net/?DotsGoOngoingGame/Move94NetVariation), [GameLosingMove](https://senseis.xmp.net/?DotsGoOngoingGame/GameLosingMove)
- **Claim:** unkx80: without the move-83 shape, the later kill of the whole Black group is impossible; if Black eyes the top, the same connection lets White destroy the bottom eye. Move 93 discussion: Bill’s reverse sente is 5 points by territory and 6 by area; White’s local count otherwise is 3 territory + 4 side − 1 stone in jeopardy = 8 if the reverse sente is played. Move 94: the ladder is broken, but after the continuation Black has 2 liberties and White has more than 2 on each side, so the three stones are not saved. Bill: White 100 was the last losing move; `a` instead holds Black’s left-half group to one eye and wins the semeai. unkx80: if Black 99 is correct, White should not play at `b`, because Black can then exchange 5 Black stones for 7 White stones.
- **Why checkable:** Read the move-83 enabling sentence, Bill’s 5 / 6 point count, the 2-liberty continuation, and the White 100 / 5-for-7 sentences.
- **Notes:** Game commentary, not a seki theorem. The Move93 URL stem in the dump is `dotsgoongoinggame-move93discussion`.

### Dots Go Ongoing Game 2 stops after three moves

- **Page:** [DotsGoOngoingGame2](https://senseis.xmp.net/?DotsGoOngoingGame2)
- **Claim:** Tas proposes a second game so they can apply what the first game taught. Only moves 1–3 are recorded: Tas, ThorAvaTahr (“I haven't learnt yet”), Tas. No score, no seki claim, no liberty count.
- **Why checkable:** Read the three-move stub.
- **Notes:** Not a finished game record.

### Notcher solution remainder was already folded in Batch 4

- **Page:** individual notcher solution pages listed in Batch 4
- **Claim:** The dump contains 29 individual solution pages from `113WSNotcher` through `322WWNotcher`, plus aliases `222WNNotcher`, `Notcher`, and `CriticalNotcher`. Batch 4 read those pages in full. Later remainder lists that still name “notcher solution pages” are stale.
- **Why checkable:** Compare the dump stems with the Batch 4 page list.
- **Notes:** No new notcher status is added here.

### Remaining unread pages after Batch 15

This batch folded the Batch 14 remainder except humour. Still available if a later pass wants more ko technique rather than glossary: `KoThreatsBasic`, `LocalKoThreat`, `Mukou`, `ApproachKo`, `Snapback`, `CaptureTwoRecaptureOne` if a dump stem exists, and `ThereAreNoKoThreatsInTheOpening`. Humour was not in this batch.

## High-value pages still not fully folded after Batch 15

Batch 15 read the Liberty / Ko / KoThreat glossary pages, FalseEye/Discussion, the two balanced Dots Go ongoing games, and re-checked the DotsGo diagrams. The Batch 3 notcher solution remainder was already folded in Batch 4. Still available: beginner and technique ko pages such as `KoThreatsBasic`, `LocalKoThreat`, `Mukou`, and `ApproachKo`.

## Batch 15 sweep stats

- Round check: `NEXT_TASKS.md` is Round 6; 0a/0b/0c already landed; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: Liberty, LibertyIntroductory, LibertyTacticalSense, Ko, Ko/Discussion, KoIntroductory, KoRules, KoThreat, KoThreat/Discussion, FalseEye/Discussion, FalseEyes, DotsGo re-read with diagrams, DotsGoOngoingGame and four subpages, DotsGoOngoingGame2
- Batches 1–14 prefix sha256 before this append: `c3e190ec24a0af3bd0b692cb545e2bb27d1d7240373b2610da42e5f4d64dd451`
- New checkable findings this batch: 16


## Batch 16 — ko technique pages, snapback, and capture-two

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 15 left beginner and technique ko pages. This batch reads those pages. Batches 1–15 above are unchanged. This batch adds **9** checkable findings.

Pages read in full: `KoThreatsBasic`, `LocalKoThreat`, `Mukou` (alias of `Muko`), `ApproachKo` plus `/Discussion`, `CaptureTwoRecaptureOne` plus `/Discussion`, `ThereAreNoKoThreatsInTheOpening`, `CanAnyMoveBeAKoThreat`. Re-read with diagram PNGs: `Snapback` (Batch 8 already folded the Under the Stones 1-for-7 snapback).

### Ko threats basic: status threats are usually 20+ points; self-useful threats are better

- **Page:** [KoThreatsBasic](https://senseis.xmp.net/?KoThreatsBasic)
- **Claim:** A ko threat threatens a follow-up gain. Categories: revive or connect a dead group; kill or disconnect a living group; reduce opponent territory or expand yours. The first two are normally largest, often 20 points or more. Worked values: `a` revive ~30; `b` monkey jump ~10; `c` connect almost 40; `d` kill at least 30; White `e` cut more than 40. Playing the connecting point `y` first can be a worse threat because the reply leaves only another dead stone. Dieter: five 2-point losing threats against a 10-point ko can erase the win.
- **Why checkable:** Read the three categories, the five worked values, and Dieter’s 2-point / 10-point arithmetic.
- **Notes:** Introductory companion to the KoThreat glossary page.

### Local ko threat: follow-up makes winning the ko irrelevant; play it first unless it loses points

- **Page:** [LocalKoThreat](https://senseis.xmp.net/?LocalKoThreat); aliases `InternalKoThreat`, `LocalKoThreats`, `LocalThreat`
- **Claim:** A local ko threat cannot be ignored, because the follow-up kills or saves the stones the ko is about. Play it before any other threat, unless it is loss-making. Remove the opponent’s local threat before the fight if possible. Example 1: Black has just taken the ko for corner life; White `a` is local because if Black connects the ko, White `b` kills. Example 2: Black’s local threat is atari on two White stones. Japanese *soba-ko* means a nearby ko threat.
- **Why checkable:** Read the cannot-be-ignored definition and the two examples.
- **Notes:** Matches the KoThreat page’s absolute-priority rule.

### Mukou is an alias of Muko

- **Page:** [Mukou](https://senseis.xmp.net/?Mukou)
- **Claim:** The dump page is an alias of `Muko`. KoThreat uses *mukou* for a threat that is not real.
- **Why checkable:** Confirm the alias page type.
- **Notes:** No independent count.

### Approach ko: one side must fill an approach liberty; a three-move approach ko is no ko

- **Page:** [ApproachKo](https://senseis.xmp.net/?ApproachKo); aliases `ApproachKos`, `Yoseko`
- **Claim:** An approach ko requires an approach move before it becomes a direct ko. In the worked diagram the ko is direct for Black and an approach ko for White: White must fill `b` before capturing four Black stones. White therefore has to win the ko twice. Black needs to ignore at most one threat; White may need to ignore one threat to take at `a` and another to play `b`. Extra liberties make two-move and three-move approach kos. Saying: a three-move approach ko is no ko. Ko-master count differs by 5 3/4 points. Japanese *yose-ko* uses *yose* as approach, not endgame. Names vary: 1-move / 1-step approach ko.
- **Why checkable:** Read the win-twice sentence, the 5 3/4 count, and the three-move saying.
- **Notes:** LibertyTacticalSense already cited approach ko. Jasiek’s `/Discussion` proposes x-ko: 0-ko direct, 1-ko one approach, and so on.

### Capture two, recapture one is legal immediately and gives Black no eye

- **Page:** [CaptureTwoRecaptureOne](https://senseis.xmp.net/?CaptureTwoRecaptureOne)
- **Claim:** The sequence is not a ko. Immediate recapture is legal. The sequence gives no eye to Black. L&D example: the marked shape plus the 1-2 point is common. Mutual mistake: both atari; White takes two, Black recaptures one, Black is dead. Correct: Black plays the 1-2 point; White cannot play `a` because of shortage of liberties; if White `b`, Black `a` lives. See also sending two returning one, and capture three recapture one. Chinese 打二还一.
- **Why checkable:** Play the dump diagram: Black takes two White stones, White immediately retakes one. Confirm the board does not restore.
- **Notes:** `tests/test_snapback_and_capture_two.py` plays that diagram. Discussion: Bill distinguishes sending-two-returning-one, where the two stones were deliberately given in self-atari.

### Snapback re-read: Black takes one, White immediately retakes three

- **Page:** [Snapback](https://senseis.xmp.net/?Snapback); aliases `Uttegae`, `UtteGaeshi`
- **Claim:** Black can capture, but the resulting Black stones have only one liberty, so White immediately captures three Black stones. Throw-in is a common way to create snapback. The 4-4 / 3-3 joseki uses a snapback threat to force a bamboo-joint connection. Chinese 倒扑; Japanese *utte-gaeshi*.
- **Why checkable:** Play the dump diagram: Black capture leaves one liberty; White retakes three.
- **Notes:** Batch 8 recorded the Under the Stones 1-for-7 snapback. This re-read adds the introductory 1-for-3 diagram, now played in tests.

### There are no ko threats in the opening is not literal; opening kos can swing 30–40 points

- **Page:** [ThereAreNoKoThreatsInTheOpening](https://senseis.xmp.net/?ThereAreNoKoThreatsInTheOpening)
- **Claim:** Charles: proverb, not literally true; apart from local threats there may be only threats to play two damaging stones against opening positions, around 30 points by feel. Alex: opening kos often collapse a position and make ponnukis, 30 points apiece; the worked corner swing is at least 15–20 territory plus influence, 30–40 total. Opening threats are smaller because stones are spread out. Clearer phrasing: there are no big enough ko threats in the opening.
- **Why checkable:** Read Charles’s 30-point feel and Alex’s 30–40 swing.
- **Notes:** Discussion: AndyPierce puts the enclosure-break threat nearer 14–15; Paul Clarke reads Charles’s 30 as deiri difference.

### Can any move be a ko threat: Bill says the unqualified yes empties the term

- **Page:** [CanAnyMoveBeAKoThreat](https://senseis.xmp.net/?CanAnyMoveBeAKoThreat)
- **Claim:** Bill: any move can *act* as a ko threat in some circumstances; he coined *virtual ko threat*. Unqualified “any move is a ko threat” makes the term meaningless. Malweth: 1-1 in an empty corner is not viable; a threat must live, escape, or have significant aji. Bob: every move is a ko threat, not necessarily an effective one; counting for who wins the ko counts only threats that will be answered.
- **Why checkable:** Read Bill’s meaning objection and Malweth’s 1-1 example.
- **Notes:** Terminology dispute, not a board formula.

### Remaining unread pages after Batch 16

Still available: `Muko` main page, `ApproachKo/Examples`, `LocalKoThreat/Solution`, `KoThreatPlayingOrder`, `LossMakingThreats`, `DirectKo`, `TwoStageKo`, and snapback problem pages. Humour was not in this batch.

## High-value pages still not fully folded after Batch 16

Batch 16 read KoThreatsBasic, LocalKoThreat, Mukou, ApproachKo, CaptureTwoRecaptureOne, ThereAreNoKoThreatsInTheOpening, CanAnyMoveBeAKoThreat, and re-read Snapback diagrams. Still available: `Muko`, `DirectKo`, `TwoStageKo`, `LossMakingThreats`, and `KoThreatPlayingOrder`.

## Batch 16 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: KoThreatsBasic, LocalKoThreat, Mukou, ApproachKo, ApproachKo/Discussion, CaptureTwoRecaptureOne, CaptureTwoRecaptureOne/Discussion, ThereAreNoKoThreatsInTheOpening, CanAnyMoveBeAKoThreat, Snapback re-read
- Batches 1–15 prefix sha256 before this append: `913a039435cd345dc3b65f9d094be2f11cdfaed8c7514771bf54e92774adeafd`
- New checkable findings this batch: 9


## Batch 17 — Muko, direct ko, two-stage ko, and threat order

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 16 left `Muko`, `DirectKo`, `TwoStageKo`, `LossMakingThreats`, and `KoThreatPlayingOrder`. This batch reads those pages plus two short subpages. Batches 1–16 above are unchanged. This batch adds **8** checkable findings.

Pages read in full: `Muko`, `DirectKo`, `TwoStageKo`, `LossMakingThreats`, `KoThreatPlayingOrder`, `ApproachKo/Examples`, `LocalKoThreat/Solution`.

### Muko is a false ko threat; aliases FalseKoThreat and Mukou

- **Page:** [Muko](https://senseis.xmp.net/?Muko); aliases `FalseKoThreat`, `Mukou`
- **Claim:** Muko (無劫 / 無コウ, literally non-threat) is a false ko threat. Worked diagram: the marked play is muko. If White plays `a` after Black fills the ko, Black can play `b`, White `c`, then Black `d`. Chinese 瞎劫.
- **Why checkable:** Read the non-threat definition and the `a`–`d` continuation.
- **Notes:** Batch 16 recorded Mukou as an alias page. This is the main page.

### Direct ko can be resolved in one move after ignoring a threat

- **Page:** [DirectKo](https://senseis.xmp.net/?DirectKo); alias `HonKo`
- **Claim:** A direct ko can be resolved in one move after ignoring the enemy ko threat, unlike approach ko, multi-stage ko, or double ko. Japanese *hon-ko* means real ko. The last approach move of an approach ko can be described as making a direct / real ko. Chinese 紧劫 / 紧气劫.
- **Why checkable:** Read the one-move resolution sentence and the contrast with approach / multi-stage / double ko.
- **Notes:** Glossary distinction used by ApproachKo.

### Two-stage ko: taking the ko produces another ko mouth

- **Page:** [TwoStageKo](https://senseis.xmp.net/?TwoStageKo); aliases `2StageKo`, `NidanKo`
- **Claim:** In a two-stage ko, taking the ko produces another ko mouth, which must be taken before winning the ko. Chinese 两手劫; Japanese *nidan-ko*.
- **Why checkable:** Read the second-ko-mouth sentence.
- **Notes:** Diagram-led; the definition is the checkable part.

### Loss-making threats: deeper threats risk loss; local threats can lose 2/3 point

- **Page:** [LossMakingThreats](https://senseis.xmp.net/?LossMakingThreats); aliases `LosingKoThreat`, `LosingKoThreats`, `LossMakingThreat`
- **Claim:** Playing a threat only because it is sente is a novice mistake. Weaker players often play loss-making ko threats until the points lost outweigh the ko. Choice diagram: `c` is usually worst (looks like a failed invasion); the kikashi-like outside threat is best taste. Summary: threats that come in deeper risk loss; threats from outside risk little. Example 2: even a local threat can lose 2/3 point on average if Black later wins the ko, so White should play it only if it is crucial. Chinese 损劫; Japanese *sonko*.
- **Why checkable:** Read the deeper/outside summary and the 2/3-point local-threat sentence.
- **Notes:** Matches LocalKoThreat’s exception for loss-making threats.

### Ko threat playing order: primary / secondary / tertiary; save large threats for hotter stages

- **Page:** [KoThreatPlayingOrder](https://senseis.xmp.net/?KoThreatPlayingOrder)
- **Claim:** Anonymous: play a threat larger than the ko, smallest such first, save the biggest; example ko 17, threats 18 then 25 then 27. HolIgor: that last statement is not absolute. Bill: primary threats must be answered; secondary are costly to ignore; tertiary prevent loss if ignored; miai pairs can be virtual threats. Remove double threats before first capturing the ko. Play losing threats as late as possible. Play threats with larger reverse sente early. On approach / hyperactive kos, save large threats for later hotter stages. If the opponent has N local threats, keep your N largest threats in reserve. Charles: local threats behave like threats of value about 250, but unlike high-value threats they should be finished before the ko is over. Simon Goss diagram: reverse sente of `b` is 0, of `a` is 1. Imagist: answering a 9-point threat against a 10-point ko can still be right if larger threats remain for a later ko. Bill: if the threat’s answer/complete difference is 9 and the ko difference is 10, each threat play gains 4.5 and each ko play gains 3 1/3, so the threat is larger than the ko.
- **Why checkable:** Read Bill’s primary/secondary/tertiary list, the N-local-threat reserve rule, and the 4.5 vs 3 1/3 arithmetic.
- **Notes:** Order rules, not a board formula.

### ApproachKo examples page is a 2007 game citation only

- **Page:** [ApproachKo/Examples](https://senseis.xmp.net/?ApproachKo/Examples)
- **Claim:** The dump page cites Liu Xingzhi vs Wen Yao, 6 December 2007, and the Chinese headline about move 73. No diagram count and no liberty formula.
- **Why checkable:** Read the citation line.
- **Notes:** Not a worked approach-ko diagram in this dump.

### LocalKoThreat solution: White wins the semeai by 2, or by 1 liberty if Black avoids a bad exchange

- **Page:** [LocalKoThreat/Solution](https://senseis.xmp.net/?LocalKoThreat/Solution)
- **Claim:** tderz: in one line White wins the semeai by 2 moves and the ko at `x` remains aji. A bad exchange loses one liberty. After stretch and atari, `a` and `b` are miai; liberties are 4 to 4 with White to move; White wins by one liberty if Black did not make the bad exchange.
- **Why checkable:** Read the win-by-2 sentence, the 4-to-4 liberty count, and the win-by-one-liberty sentence.
- **Notes:** Game commentary attached to LocalKoThreat Example 3.

### Remaining unread pages after Batch 17

Still available: `DirectKo/Discussion`, `TwoStageKo/Discussion`, `TwoStageKoExamples`, `LossMakingThreat` alias page, snapback problem pages, and `ThreeStageKo`. Humour was not in this batch.

## High-value pages still not fully folded after Batch 17

Batch 17 read Muko, DirectKo, TwoStageKo, LossMakingThreats, KoThreatPlayingOrder, ApproachKo/Examples, and LocalKoThreat/Solution. Still available: `ThreeStageKo`, `TwoStageKoExamples`, and the DirectKo / TwoStageKo discussion pages.

## Batch 17 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: Muko, DirectKo, TwoStageKo, LossMakingThreats, KoThreatPlayingOrder, ApproachKo/Examples, LocalKoThreat/Solution
- Batches 1–16 prefix sha256 before this append: `937134173caf457eee8826cea459db5bfc6b58c4328d5687c14a63aa5ec01eca`
- New checkable findings this batch: 8


## Batch 18 — three-stage ko and two-stage examples

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 17 left `ThreeStageKo`, `TwoStageKoExamples`, and the DirectKo / TwoStageKo discussion pages. This batch reads those pages. Batches 1–17 above are unchanged. This batch adds **6** checkable findings.

Pages read in full: `ThreeStageKo`, `TwoStageKoExamples`, `TwoStageKo/Discussion`, `DirectKo/Discussion`, `TwoStepKoTwoStageKoDiscussion`.

### Three-stage ko: Black fill +3, White three legs then fill −4; each move 1 2/5

- **Page:** [ThreeStageKo](https://senseis.xmp.net/?ThreeStageKo)
- **Claim:** A ko that must be taken more than once is a multi-stage / iterated ko; Japanese *dan ko*. Simple three-stage example: if Black fills, score is 3 for Black. If White takes three legs and then fills, score is 4 for White. Each move gains 1 2/5. Count in the original position is 1 3/5. Bill: five moves make a 7-point difference, so each move averages 7/5. Very long iterated kos exist; more than four legs is rare. Karl proposes miai value `(3n−2)/(n+2)` for an n-stage iterated ko; Bill says the count is more complicated than that.
- **Why checkable:** Compute 3−(−4)=7, 7/5=1 2/5, and read the 1 3/5 count.
- **Notes:** Karl’s closed form is disputed on-page.

### Two-stage examples: Sakata nidan ko can look like three legs

- **Page:** [TwoStageKoExamples](https://senseis.xmp.net/?TwoStageKoExamples)
- **Claim:** Example from Sakata, *How to Count*, p. 12: after the marked take, Black to play saves a large group in the centre and leaves a two-stage ko in the bottom left. At first glance it looks three-stage. If White takes, local temperature drops and a sente ko remains; the apparent third leg is not part of the hotter two-stage ko. The page then says that may be wrong because of interaction with the bottom, and that Sakata still called it nidan ko.
- **Why checkable:** Read the two-stage / apparent-third-leg sentences and the later doubt.
- **Notes:** Not a settled temperature theorem.

### Two-stage discussion: an unfavourable two-stage ko is better than an unfavourable approach ko

- **Page:** [TwoStageKo/Discussion](https://senseis.xmp.net/?TwoStageKo/Discussion)
- **Claim:** Andre Engels: if you win the first ko of an approach ko you next fight a normal ko; if you win the first ko of a two-stage ko you fight a favourable two-stage ko. So an unfavourable two-stage ko is better than an unfavourable approach ko.
- **Why checkable:** Read Engels’s comparison sentence.
- **Notes:** Strategic comparison, not a liberty count.

### DirectKo discussion: Bill asks whether dan ko is hon ko

- **Page:** [DirectKo/Discussion](https://senseis.xmp.net/?DirectKo/Discussion)
- **Claim:** Bill asks whether a dan ko is not a hon ko. Jasiek: English “step ko” is often used for kos that if won lead to further kos on nearby intersections; a simple x-ko term does not cover that.
- **Why checkable:** Read Bill’s question and Jasiek’s step-ko gloss.
- **Notes:** Terminology only.

### Two-step / two-stage discussion: English names conflict; LD24 corner graph is sente-like

- **Page:** [TwoStepKoTwoStageKoDiscussion](https://senseis.xmp.net/?TwoStepKoTwoStageKoDiscussion)
- **Claim:** Bill: two-stage ko is used for yose-ko in only one literature place; otherwise it means nidan ko. Robert Pauli wants approach/shift names. John F.: Davies *Tesuji* 1975 p. 48 calls nidan-ko two-stage ko and uses multistep / approach-move ko for the other family. Bill’s LD24 corner graph: current node C; B–C is a sente ko by temperature; Black’s play from C to B raises local temperature from 1/3 to 7/9. Bill later suggests *ambiguous ko*. He also notes four discussions were merged onto this page. Closing note: because of dame outside the kos there is no territory; one White ko stone is dead but cannot be removed.
- **Why checkable:** Read the 1/3 to 7/9 temperature sentence and the dead-but-unremovable stone sentence.
- **Notes:** Mostly terminology. The temperature numbers are checkable if the LD24 diagram is reconstructed later.

### Remaining unread pages after Batch 18

Still available: `MultiStageKo`, `DanKo`, `TwoStepKo`, `LopsidedKos`, snapback problem pages. Humour was not in this batch.

## High-value pages still not fully folded after Batch 18

Batch 18 read ThreeStageKo, TwoStageKoExamples, and the DirectKo / TwoStageKo / TwoStep discussion pages. Still available: `MultiStageKo`, `DanKo`, `TwoStepKo`, and `LopsidedKos`.

## Batch 18 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: ThreeStageKo, TwoStageKoExamples, TwoStageKo/Discussion, DirectKo/Discussion, TwoStepKoTwoStageKoDiscussion
- Batches 1–17 prefix sha256 before this append: `fe5d4cc845210f94f882b614386400bee912f27ec5c7c7569c19982e61ef3bf8`
- New checkable findings this batch: 6


## Batch 19 — multi-stage aliases, two-step naming, ko types, lopsided kos

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 18 left `MultiStageKo`, `DanKo`, `TwoStepKo`, and `LopsidedKos`. This batch reads those pages plus `KoTypes` and the `IteratedKo` alias. Batches 1–18 above are unchanged. This batch adds **6** checkable findings.

Pages read in full: `MultiStageKo`, `IteratedKo` (alias), `DanKo`, `TwoStepKo`, `KoTypes`, `LopsidedKos`.

### Multi-stage ko: taking the ko produces another ko; aliases IteratedKo and StageKo

- **Page:** [MultiStageKo](https://senseis.xmp.net/?MultiStageKo); aliases `IteratedKo`, `IteratedKos`, `StageKo`
- **Claim:** Also called iterated ko, or *dan ko* in Japanese. Taking the ko simply produces another ko which must also be won; this may continue for several stages. Examples live on TwoStageKo and ThreeStageKo. `IteratedKo` is an alias page of MultiStageKo.
- **Why checkable:** Read the produces-another-ko sentence and confirm the alias.
- **Notes:** Glossary head for the two-stage / three-stage pages already folded.

### Dan ko means iterated ko; nidan and sandan alias two-stage and three-stage

- **Page:** [DanKo](https://senseis.xmp.net/?DanKo)
- **Claim:** Literal translation of *dan ko* is step ko, but that English phrase has also been used for approach kos. Unambiguous translation: iterated ko. SL consensus: Multi-Stage Ko. A nidan ko is aliased as two-stage ko; a sandan ko as three-stage ko.
- **Why checkable:** Read the nidan / sandan alias sentences.
- **Notes:** Naming page.

### Two-step ko is ambiguous: SL says use two-stage ko or approach ko

- **Page:** [TwoStepKo](https://senseis.xmp.net/?TwoStepKo)
- **Claim:** Two-step ko has two English meanings. First: taking the ko produces another ko mouth — use two-stage ko. Second: after winning the ko one must make an approach move and fight again — use approach ko / one-move approach ko. SL advises avoiding “two-step ko.” Davies coined the second usage in *Life and Death* (1975). Chinese 二手劫.
- **Why checkable:** Read the two numbered meanings and the avoid-the-term instruction.
- **Notes:** Matches the Batch 18 discussion page.

### Ko types: classify by context, fight nature, L&D, cycle, value, and shape

- **Page:** [KoTypes](https://senseis.xmp.net/?KoTypes)
- **Claim:** Classification axes: positional context (hanami-ko, game-deciding ko); nature of fight (hon-ko, two-stage, three-stage, approach, rogue, ten-thousand-year); life and death; cycle length (2-move basic ko, 3-move sending-two-returning-one, long cycles); value (half-point, real half-point, placid, active, hyperactive); shape (double, triple, quadruple, multiple, moonshine, molasses, eternal life/ko, round-robin, sending two returning one, pinwheel). Jasiek L&D top level: fighting kos, disturbing kos, semi-stable kos, default unknown kos. Disturbing death includes dead ko, double disturbing death, closed death. Disturbing life includes 1-eye flaw. Semi-stable includes molasses open/closed kill and molasses life. Location: external vs internal ko.
- **Why checkable:** Read the six axes and the 2-move / 3-move cycle counts.
- **Notes:** Index page. 1-eye-flaw remains a ruleset-split adversarial fixture.

### Lopsided kos: first diagram needs threats larger than White’s corner; second is lopsided for White

- **Page:** [LopsidedKos](https://senseis.xmp.net/?LopsidedKos); alias `LopsidedKo`
- **Claim:** First diagram: if White starts at `a` and loses, she loses the lower-right corner; if Black loses, he loses the lower-edge group. White needs threats larger than her corner, at least 15; a 10-point threat is not enough. Bill: if Black is komaster, White connects with sente, local result −1. If White is komaster, miai value 12 1/3, local count −2 1/3. No-komaster method: local count −1, Black connects with sente. Second diagram: White already has the marked stone, so losing the ko loses only that edge stone; Black may lose a group worth over 20. A 10-point White threat then leaves White 4 points better than connecting at `b`. Once set up, miai value 10 1/3. Black komaster: local count −6 1/3. White komaster: play at `a` miai value 9, local count −9. No-komaster: −7 2/3. tderz: reckless White start lets Black count 43 points with one move `c`; reckless Black start lets White earn 24 with one connection.
- **Why checkable:** Read the 15-point / 10-point comparison, the −1 / 12 1/3 / −2 1/3 counts, and the 10 1/3 / −6 1/3 / −9 / −7 2/3 counts.
- **Notes:** Evaluation commentary. Bill: once the ko is made it is direct for both; like a 10,000-year ko / seki-like start.

### Remaining unread pages after Batch 19

Still available: snapback problem pages, `HanamiKo`, `RogueKo`, `FindingAKo`, `HalfPointKo` re-read. Humour was not in this batch.

## High-value pages still not fully folded after Batch 19

Batch 19 read MultiStageKo, DanKo, TwoStepKo, KoTypes, and LopsidedKos. Still available: `HanamiKo`, `RogueKo`, `FindingAKo`, and snapback problem pages.

## Batch 19 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: MultiStageKo, IteratedKo, DanKo, TwoStepKo, KoTypes, LopsidedKos
- Batches 1–18 prefix sha256 before this append: `866f9558e4501f9890b6833a50190542a76db5224ef35f2f68461d7509b021b0`
- New checkable findings this batch: 6


## Batch 20 — hanami ko, rogue ko, finding a ko, and snapback workshop 0–16

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 19 left `HanamiKo`, `RogueKo`, `FindingAKo`, and snapback problem pages. This batch reads those named ko pages plus Snapback Workshop problems 0–16. `HalfPointKo` was already folded in Batch 3 (miai 1/3) and is not re-counted. Batches 1–19 above are unchanged. This batch adds **25** checkable findings.

Pages read in full: `HanamiKo`, `HanamiKo/Discussion`, aliases `FlowerViewingKo` and `PicnicKo`, `RogueKo`, `FindingAKo`, `SnapbackWorkshop`, `SnapbackProblem0` plus `/Attempts` (dump has no surviving solution page; the problem page still shows `/ Solution ?`), `SnapbackProblem1`–`16` and their solution subpages.

### Hanami ko is unilaterally favourable; losing often costs only half a point

- **Page:** [HanamiKo](https://senseis.xmp.net/?HanamiKo); aliases `FlowerViewingKo`, `PicnicKo`
- **Claim:** Japanese *hanami ko* literally means flower-viewing ko. It is a unilaterally favourable ko fight: winning inflicts major damage, losing is only a tiny loss, often half a point. The gain is either the large follow-up from the ko, or more commonly the follow-up from a ko threat the opponent must ignore. Chinese 花见劫 / 看花劫 mean flower-viewing ko; 无忧劫 means ko with no worries. `FlowerViewingKo` and `PicnicKo` are alias pages of HanamiKo.
- **Why checkable:** Read the half-point loss sentence and confirm both aliases.
- **Notes:** KoTypes already listed hanami-ko as a positional-context class.

### Hanami examples: two-stage hanami for Black; White can destroy Black’s corner

- **Page:** [HanamiKo](https://senseis.xmp.net/?HanamiKo)
- **Claim:** Example 1: after the marked exchange White would live, but the later sequence risks everything in a two-stage hanami ko for Black. Example 2: the marked White play starts a hanami ko for White. Even if Black wins the ko, the best he can do is connect. White, winning the ko, may capture at `a` and destroy Black’s corner. In this example White’s follow-up is relatively small; other hanami kos can be dozens of points or the life of major groups.
- **Why checkable:** Read the two-stage sentence and the capture-at-`a` / destroy-the-corner sentence.
- **Notes:** Example 2 is the lopsided-follow-up case later cited from LopsidedKos.

### Hanami discussion: lopsidedness is real; history matters; safe +0 versus ko +30 / −5

- **Page:** [HanamiKo/Discussion](https://senseis.xmp.net/?HanamiKo/Discussion)
- **Claim:** Jasonred and eretan say a zero-sum game cannot have a picnic ko, because the total stake is the same for both sides. Bob Myers: lose the ko and the opponent makes a 50-point capture; win it and you only connect a half-point ko. Bill: one player has more at stake; looking only at the current local position, you can rarely call a ko a hanami ko — you have to know the history, typically a missed threat or a mistake. Bob McGuigan: if one side loses one point and the other a group, the heavy side must ignore a threat larger than the light side’s loss. Dieter: play safe and the local score is +0; start the ko and it is +30 or −5.
- **Why checkable:** Read the 50-point / half-point comparison, Bill’s history sentence, and Dieter’s +0 / +30 / −5 numbers.
- **Notes:** Terminology dispute, not a liberty count. Charles Matthews adds that theory and “playing for money” diverge.

### Rogue ko: Mathematical Go names it but does not define it; approach-like with extra options

- **Page:** [RogueKo](https://senseis.xmp.net/?RogueKo)
- **Claim:** Rogue kos are mentioned in *Mathematical Go* but “are not defined (!)” on that citation. For the most part they act like approach kos with additional options. The worked example is Tsumego from Games 20.
- **Why checkable:** Read the undefined footnote and the approach-kos-with-additional-options sentence.
- **Notes:** KoTypes listed rogue among fight-nature classes.

### Rogue example: White’s local threat makes Black’s approach save 1 point; sacrifice only if aji at `a` exceeds 1

- **Page:** [RogueKo](https://senseis.xmp.net/?RogueKo)
- **Claim:** Black usually prefers a bent-four corner shape to the outside approach, because that lets him take the second ko first. Here White’s local ko threat makes the approach better as a rule. White 1 throws in to stop the bent four and can use White 3 as a local threat for the later direct ko. Usual continuation: Black makes bent four, White takes; White 8 takes; Black plays 2-1; White throws in for the direct ko and uses the local threat at 6 to take first. Because of that local threat, Black’s sacrifice does not win the second-stage first take. Looking only at the corner, Black 1 eliminates White’s threat and is also an approach move; it saves 1 point locally no matter who wins the ko. Black should sacrifice only when the aji at `a` gains more than 1 point.
- **Why checkable:** Read the saves-1-point sentence and the more-than-1-point aji sentence.
- **Notes:** Bill Spight commentary on the Tsumego from Games 20 diagram.

### Finding a ko: last resort for a dying group; live-in-ko is a third status

- **Page:** [FindingAKo](https://senseis.xmp.net/?FindingAKo)
- **Claim:** There is no reason to play a ko if you do not have to. If a group would die if left alone, turning it into a ko can make sense, unless a larger play exists elsewhere. Besides dead and alive, one must know which groups can “live in ko.” MortenPahle’s example: Black can force the White group to live or die through ko; Black must find the first ko threat after White `a`.
- **Why checkable:** Read the live-in-ko sentence and the first-threat-after-White-`a` sentence.
- **Notes:** Advanced strategy page on the KoFighting path.

### Ko threat without playing the ko: 4-point reduction becomes 5, a 1-point gain; several times can exceed 10

- **Page:** [FindingAKo](https://senseis.xmp.net/?FindingAKo)
- **Claim:** ArnoHollosi: if well ahead in ko threats, force plays that may become ko. Instead of reducing territory by 4, start a ko that if won reduces by 12. If the opponent retreats to avoid the ko, the reduction is e.g. 5 rather than 4 — a gain of 1 without playing ko or spending threats. Several such threats across the board can yield 10 points or more. Thickness matters because a thick position leaves the opponent few ko threats.
- **Why checkable:** Compute 5−4=1 and read the 12-point / 10-point sentences.
- **Notes:** iopq’s game note: mistaking unconnected “two eyes” for life let the opponent wait for a big threat, start the ko, kill the group, and remove the biggest threat.

### Snapback Workshop indexes problems 1–41 plus related exercises

- **Page:** [SnapbackWorkshop](https://senseis.xmp.net/?SnapbackWorkshop)
- **Claim:** A problem path ordered by difficulty so a deshi sees snapbacks always and far ahead. The thumbnail/text index runs 1 through 41, with 3a and 3b. Related items: Capturing Race Exercise 3, Beginner Exercises 16/41/63, Kyu Exercises 6/17/116, Double Snapback. Problem 0 exists as a workshop page with Prev SnapbackProblem3 / Next SnapbackProblem4, outside the 1–41 thumbnail list.
- **Why checkable:** Count the 1–41 index and read the related-exercise list.
- **Notes:** Problem 30 is an alias of CapturingRaceExercise12; problem 32 is an alias of RTGProblem10. Those two aliases were not re-solved here.

### Snapback Problem 0: remove a liberty; defend and the group is snapback; connect and Black wins the race by one liberty

- **Page:** [SnapbackProblem0](https://senseis.xmp.net/?SnapbackProblem0) and `/Attempts`
- **Claim:** The dump problem page has a diagram and Attempts, and still shows `/ Solution ?` with no surviving solution HTML. Fernobob’s attempt: the marked play removes one of White’s liberties. If White defends, the next Black play catches the group in snapback. If White connects, Black wins the capturing race by one liberty.
- **Why checkable:** Read the one-liberty capturing-race sentence on the Attempts page.
- **Notes:** Incomplete dump page; the attempt is the only surviving prose.

### Snapback Problem 1: taking the marked White stone lets White retake three; 1 is endgame gote

- **Page:** [SnapbackProblem1](https://senseis.xmp.net/?SnapbackProblem1) and `/Solution`
- **Claim:** Task: prove that the numbered play 1 is endgame gote. Solution: when Black takes the marked White stone, White immediately takes back the three Black stones, and Black has to defend at `a`. SAS: Black would rather play at `a` and leave the capture as a possible ko threat. unkx80: outside aji remains, such as Black `a` then `b` atari; Black shouldn’t play the small capture anyway.
- **Why checkable:** Read the retake-three and defend-at-`a` sentences.
- **Notes:** Advanced tesuji problem; first workshop item after the unnumbered 0.

### Snapback Problem 2: Black 1 threatens the marked stones by snapback at `a` and destroys a potential eye there

- **Page:** [SnapbackProblem2](https://senseis.xmp.net/?SnapbackProblem2) and `/Solution`
- **Claim:** Black 1 threatens the marked White stones via a snapback starting at `a`. It also destroys a potential White eye at `a`. If White ignores and expands territory, Black wins the marked stones. White 4 is a mistake and the follow-up compounds it. The page then shows White’s best response.
- **Why checkable:** Read the snapback-at-`a` and destroy-eye-at-`a` sentences.
- **Notes:** Beginner problem.

### Snapback Problem 3: Hikaru no Go double throw-in; White ends in atari

- **Page:** [SnapbackProblem3](https://senseis.xmp.net/?SnapbackProblem3) and `/Solution`
- **Claim:** Black first. The problem was shown by Umezawa Yukari in *Hikaru no Go*. Solution: Black throws in, White takes; Black throws in again, White must take or risk snapback at `a`. Tas: rather play the one at `b`? This is a double snapback. After the second take White is in atari.
- **Why checkable:** Read the two throw-in sentences and the White-in-atari sentence. `tests/test_snapback_workshop_problems.py` plays the top-edge crop: throws at the shared point, White takes twice, and the large White group is left with one liberty.
- **Notes:** Immediate recapture is legal on this board; the sequence is snapback/throw-in, not a ko-rule test.

### Snapback Problem 4: corner is ko; White should play `a` before `c` so Black makes the first ko threat

- **Page:** [SnapbackProblem4](https://senseis.xmp.net/?SnapbackProblem4) and `/Solution`
- **Claim:** Status of the corner: ko. Scartol/HolIgor: Black’s first play threatens snapback at `a`; White connecting lets Black play `b` for a ko on the whole group. Bob Myers: White’s correct response is `a`, not `c`. After White `a`, Black `b`, White takes at `c`, and Black must make the first ko threat. If White plays `c` first, Black takes at `b` and White must make the first threat. UffeHellum: case 1, White starts a 30-point ko and later captures a 25-point ko while keeping the corner; case 2, White connects first and Black needs one extra 30-point threat.
- **Why checkable:** Read Myers’s `a`-before-`c` sentence and the 30 / 25 point ko numbers.
- **Notes:** Ko status is an SL reading. This batch does not add a board test that requires a ko-recapture ban.

### Snapback Problem 5: if Black sets up the snapback first, White must win the ko to survive

- **Page:** [SnapbackProblem5](https://senseis.xmp.net/?SnapbackProblem5) and `/Solution`
- **Claim:** Black first; harder than Problem 4. Confused: if Black sets up the snapback first, White needs to win the ko to survive.
- **Why checkable:** Read the win-the-ko-to-survive sentence.
- **Notes:** Endgame / Xuanxuan Qijing path. Same ko-rule caveat as Problem 4.

### Snapback Problem 6: yose; extending lets White descend and makes the later capture a snapback

- **Page:** [SnapbackProblem6](https://senseis.xmp.net/?SnapbackProblem6) and `/Solution`
- **Claim:** Yose, Black first. A wrong move still happens at high kyu. Klaus added two stones so the solution move is a good yose move. Scartol: if Black extends to `a`, White descends to `b`, and Black cannot take the marked White stone because White immediately snapbacks. Dieter: the diagram says yose, so White making two eyes is not the issue. Jasonred’s “side triangle” rule: never extend to `a` unless sacrificial or stones already sit on both `b` and `c`.
- **Why checkable:** Read the extend-to-`a` / descend-to-`b` snapback sentence and Klaus’s two-stone note.
- **Notes:** Intermediate endgame.

### Snapback Problem 7: Black escapes; saving the marked stone leaves White unable to take at `d` because of snapback

- **Page:** [SnapbackProblem7](https://senseis.xmp.net/?SnapbackProblem7) and `/Solution`
- **Claim:** Black to escape. After Black’s first play White must take at `a` to save the marked stone, or run the two stones to `b`. White may also stretch to `c`. If White saves the marked stone, Black plays at `b`, and White cannot take at `d` because of a snapback. If White plays the other way, Black just takes White’s stone.
- **Why checkable:** Read the cannot-take-at-`d` snapback sentence.
- **Notes:** Beginner. Problem 8 refers back to this position.

### Snapback Problem 8: the right edge of the diagram is not the board corner; White 4 at `a` fails as in Problem 7

- **Page:** [SnapbackProblem8](https://senseis.xmp.net/?SnapbackProblem8) and `/Solution`
- **Claim:** Black first. One line reduces to Snapback Problem 7. Charles: the right edge of the diagram is not the corner of the board; White’s fourth move depends on the outside. White 4 at `a` is a failure, as in Problem 7. White 4 at `b` needs a strong outside; `c` is riskier. unkx80: immediately capturing the Black stone is naive; if Black then connects, the Black group dies. Later summary: White can prevent Black escaping only with a strong outside position.
- **Why checkable:** Read Charles’s not-the-corner sentence and the White-4-at-`a` failure sentence.
- **Notes:** Intermediate. Outside assumptions are explicit.

### Snapback Problem 9: White 2 is a mistake; Black captures; a snapback line is optional; White `a` can make an approach ko

- **Page:** [SnapbackProblem9](https://senseis.xmp.net/?SnapbackProblem9) and `/Solution`
- **Claim:** White 2 is a mistake; punish. Source: Dieter, Tsume Go from Games 17. Instead, White could try `a`, and after Black `b` set up a ko with `c`. That is an approach ko and difficult for White. White is eyeless if `b` is played instead of the marked point; Black throws in and gets an eye in the corner. Solution: Black captures; no snapback is required. Black 5 at 3. Because this is a snapback workshop, a snapback solution is also shown.
- **Why checkable:** Read the approach-ko sentence and the no-need-for-snapbacks sentence.
- **Notes:** Advanced. Capture here is ordinary, not a ko-rule fixture.

### Snapback Problem 10: direct capture of three Black stones costs White 2 points versus the snapback line

- **Page:** [SnapbackProblem10](https://senseis.xmp.net/?SnapbackProblem10) and `/Solution`
- **Claim:** Beginner endgame. Correct sequence is not the first illustrated line; the next diagram is best for both. Wrong sequence: if White does not know snapback and directly captures the three Black stones, Black is better off by 2 points.
- **Why checkable:** Read the better-off-by-2-points sentence. The test file plays the dump diagram: White’s immediate capture at the top takes three Black stones and leaves three liberties; the snapback line is White’s adjacent play, Black takes one, White retakes four. That recapture does not restore the board.
- **Notes:** Snapback, not ko. No ko-rule assertion.

### Snapback Problem 11: Black 5 at 3; the two legs are symmetric

- **Page:** [SnapbackProblem11](https://senseis.xmp.net/?SnapbackProblem11) and `/Solution`
- **Claim:** Black goes first. Solution diagram: Black 5 at 3. Which leg does White want to lose? unkx80: correct. ProtoDeuteric: both legs look equal. Tas: the shape is entirely symmetric, so it does not matter; in a real game the whole board would decide.
- **Why checkable:** Read the Black-5-at-3 sentence and Tas’s symmetry sentence.
- **Notes:** Beginner.

### Snapback Problem 12: White is dead; the snapback throw-in saves Black; the other variation loses an eye-versus-no-eye semeai

- **Page:** [SnapbackProblem12](https://senseis.xmp.net/?SnapbackProblem12) and `/Solution`
- **Claim:** Save Black stones; corner variation. Scartol: Black’s move threatens the snapback throw-in at `a`. White cannot use the double-capture at `b`, because Black immediately takes and has room for the snapback. unkx80: White cannot recover the corner. abcd_z: White is dead; an attempt at `a` leads to snapback at `b`. HolIgor: the last-diagram variation fails. White captures and wins the semeai by an eye against no eye. If Black `a`, White captures with `b`; if Black `b`, White plays `c` and Black is still short of liberties.
- **Why checkable:** Read the White-cannot-recover sentence and the eye-against-no-eye sentence.
- **Notes:** Beginner.

### Snapback Problem 13: White dies; the original `@ a` defence loses; a five-stone snapback still kills

- **Page:** [SnapbackProblem13](https://senseis.xmp.net/?SnapbackProblem13) and `/Solution`
- **Claim:** Black first. After Black’s first play, `a` or `b` kills White. Several “White lives” diagrams are marked as things that don’t work. The original solution had White at `a`, which loses. A later try to secure an eye still fails: Black ataris, White kills the Black stone, and the position returns to a basic snapback in which Black kills the five marked White stones at `a`. White’s other try is self-atari.
- **Why checkable:** Read the five-marked-stones snapback sentence and the original-`@ a`-loses sentence.
- **Notes:** Advanced.

### Snapback Problem 14: Black cannot play the named point without snapback; White secures the ko by taking a stone

- **Page:** [SnapbackProblem14](https://senseis.xmp.net/?SnapbackProblem14) and `/Solution`
- **Claim:** Endgame; assume ko threats favour White. Dieter: this is why it is a snapback problem — Black cannot play the named point without being caught in a snapback. Dansc: White does not connect the ko, but secures it by taking a stone, a large gain for White. Another comment: White would like to play the ko point if the ko is favourable; Black can set up a very large ko.
- **Why checkable:** Read Dieter’s cannot-play-without-snapback sentence and Dansc’s take-a-stone sentence.
- **Notes:** Advanced. Ko-threat assumption is explicit; no board ko-rule test.

### Snapback Problem 15: Black owns 5 points and need not defend the double atari

- **Page:** [SnapbackProblem15](https://senseis.xmp.net/?SnapbackProblem15) and `/Solution`
- **Claim:** Counting problem. Answer: Black owns 5 points of territory. Reason: Black does not need to defend at all. Even if White has filled every outside liberty, Black need not defend against the double atari at `a`. Illustration: White double atari, Black connects, White captures two Black stones, then the snapback. Territory count: cancel White’s two dead stones against Black’s two prisoners and 5 points remain.
- **Why checkable:** Read the 5-point answer and the two-dead / two-prisoners cancellation.
- **Notes:** Advanced. The dump diagram was read; this batch does not add a Problem 15 board test because the solution snapback crop was not replayed as a finished liberty proof.

### Snapback Problem 16: White dies; the snapback of the circled stones does not save the group

- **Page:** [SnapbackProblem16](https://senseis.xmp.net/?SnapbackProblem16) and `/Solution`
- **Claim:** Determine the status of the White group. White dies a slow death. White 5 and 7 at 3, Black 6 at 1. Best resistance sets up a snapback to catch the marked stones, but after Black 4 White can snap back the circled stones and still is not saved. After the later Black play, White cannot set up another snapback because of the liberty at `a`. Playing 2 in 3 also fails: Black captures the marked stone, White tries a ko, Black declines and connects, and White has only one real eye. Capturing the two Black stones first makes White die even faster. Related: RTG Problem 20.
- **Why checkable:** Read the snapback-will-not-save sentence and the one-real-eye sentence.
- **Notes:** Advanced. UnderTheStones path also cites this problem.

### Remaining unread pages after Batch 20

Still available: Snapback Workshop problems 17–41 and their solution / attempts / discussion subpages; `DoubleSnapback`; `MoveOneSpaceFurtherWithSnapback`; `HalfPointKo` remains already folded. Humour was not in this batch. Problem 0 still has no surviving solution HTML.

## High-value pages still not fully folded after Batch 20

Batch 20 read HanamiKo, RogueKo, FindingAKo, SnapbackWorkshop, and Snapback Problems 0–16. Still available: Snapback Problems 17–41, `DoubleSnapback`, and `MoveOneSpaceFurtherWithSnapback`.

## Batch 20 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: HanamiKo, HanamiKo/Discussion, FlowerViewingKo, PicnicKo, RogueKo, FindingAKo, SnapbackWorkshop, SnapbackProblem0, SnapbackProblem0/Attempts, SnapbackProblem1–16 and solution subpages
- Batches 1–19 prefix sha256 before this append: `945e44c1f24227f2163da15f31ad54ed359294deb4651692a73f7e560925898d`
- New checkable findings this batch: 25

## Batch 21 — snapback workshop 17–41, double snapback, and move one space further

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 20 left Snapback Problems 17–41, `DoubleSnapback`, and `MoveOneSpaceFurtherWithSnapback`. This batch reads those pages in full from the 2009 dump. `HalfPointKo` remains already folded. Batches 1–20 above are unchanged. This batch adds **27** checkable findings.

Pages read in full: `SnapbackProblem17`–`29` and surviving solution / attempts / discussion subpages; alias pages `SnapbackProblem30` and `SnapbackProblem32`; `SnapbackProblem31` and solution; `SnapbackProblem33` and `/Attempt`; `SnapbackProblem34`–`41` and surviving solution / attempts / discussion subpages; `DoubleSnapback` plus `attempts0`–`attempts5`, `Solution4`, and `Solution5`; `MoveOneSpaceFurtherWithSnapback` and `/Discussion`. Dump gaps: Problem 23 has no solution HTML and is marked unsolved; Problem 25 and 26 solution pages are diagram-only; Problem 33 has no solution HTML and is marked unsolved; Problem 41 shows `/ Attempts ?` with no surviving attempts HTML; DoubleSnapback Solution1–3 are `?` with no HTML; `attempts0` and `Attempts5` have no content.

### Snapback Problem 17: White dies (9 at 5); without the side connection Black destroys first-line eyes

- **Page:** [SnapbackProblem17](https://senseis.xmp.net/?SnapbackProblem17) and `/Solution`
- **Claim:** Advanced; Black first. Also on the Xuanxuan Qijing path between problems 111 and 113. Solution: after Black 1, one White line dies with 9 at 5. If White plays 6 at 8, Black 7 at 5 and Black 9 at 7. If White does not connect to the side, Black can destroy all eyes on the first line. HolIgor: Correct.
- **Why checkable:** Read the 9-at-5 caption and the first-line eyes sentence.
- **Notes:** Xuanxuan alias is truncated in the dump sidebar as `XuanxuanQijingPro...`.

### Snapback Problem 18: simplest defence lets White snap back four; Black 1 is a nose tesuji

- **Page:** [SnapbackProblem18](https://senseis.xmp.net/?SnapbackProblem18) and `/Solution`
- **Claim:** Intermediate. HolIgor: White’s circled play hoped to use aji; Black played `a` and two stones were caught in a ladder. If Black defends the two stones in the simplest way, White has a snapback to capture four stones. Black 1 both breaks the ladder and prevents a snapback. After Black 5 White would hardly get two eyes. Charles Matthews: Black 1 is a nose tesuji. After Black 1 the snapback does not work anymore.
- **Why checkable:** Read the capture-four sentence and the nose-tesuji sentence.
- **Notes:** Whole-board diagram. This batch does not add a Problem 18 board test.

### Snapback Problem 19: White 1 threatens a snapback at White 2; Black at `a` or `b` is useless

- **Page:** [SnapbackProblem19](https://senseis.xmp.net/?SnapbackProblem19) and `/Solution`
- **Claim:** White first. The workshop title is called a big hint. dougm: White 1 threatens to play White 2, capturing in snapback. Black at `a` or `b` is useless.
- **Why checkable:** Read the White-2 snapback sentence and the `a`-or-`b` sentence.
- **Notes:** Advanced tesuji.

### Snapback Problem 20: White ataris the marked stone, then needs to win a corner ko twice

- **Page:** [SnapbackProblem20](https://senseis.xmp.net/?SnapbackProblem20) and `/Solution`
- **Claim:** White first. White needs to give atari to the marked Black stone, otherwise Black takes one of the two remaining liberties of the top White group or takes the single White stone. Solution: White 1 atari, then White 3 sets up a corner ko. White needs to win this ko twice to kill Black. A reference diagram shows the snapback that should be considered. Failure: careless White 1; if Black 2 descends instead of capturing at `a`, White is completely dead.
- **Why checkable:** Read the win-the-ko-twice sentence and the descend-instead-of-capture sentence.
- **Notes:** Ko status is an SL reading. This batch does not add a board test that requires a ko-recapture ban.

### Snapback Problem 21: Black `a` instead of Black 3 dies in snapback; capturing two lets White throw in

- **Page:** [SnapbackProblem21](https://senseis.xmp.net/?SnapbackProblem21) and `/Solution`
- **Claim:** Black first. If Black `a` instead of Black 3, White plays at White 3 and Black dies in snapback. Double-snapback diagram: if Black captures two stones, White wins with a throw-in at the marked point. Bad variation: White 2 kills unconditionally.
- **Why checkable:** Read the Black-`a` snapback sentence and the throw-in sentence.
- **Notes:** Intermediate.

### Snapback Problem 22: placement captures four in sente or threatens the whole group; wise defence still gives White ten points

- **Page:** [SnapbackProblem22](https://senseis.xmp.net/?SnapbackProblem22) and `/Solution`
- **Claim:** White first yose. Placement at 1 lets White capture four Black stones in sente or break along the first line. White 1 threatens snapback at `a`. Simple Black 2 loses the left-side group; after White 9 White wins the capturing race by one move. Black should give up the four stones; White still gains ten points in sente. Charles: Black loses about 6 points in gote on one resistance. HolIgor: placement White 1 gives White sente. Bill: simply connecting takes sente. If Black is surrounded, one ko looks orthodox unless Black is komaster.
- **Why checkable:** Read the ten-points-in-sente sentence and the capturing-race-by-one-move sentence.
- **Notes:** Also on the YoseFromGames path. Ko-master line is commentary; no ko-rule test.

### Snapback Problem 23 is unsolved; Bill’s `B4` is bad and one variation features a snapback

- **Page:** [SnapbackProblem23](https://senseis.xmp.net/?SnapbackProblem23)
- **Claim:** Intermediate yose. After the circled White play, Black’s circled sente and the numbered replies were a mistake: Punish. White closed territory and penetrated with White 7 in sente, but missed an opportunity. Bill: Black 4 is bad; White 5 threatens the placement at Black 6. HolIgor: Bill’s answer is correct; one variation features a snapback. Bill later: Black 1 connects, then if White 2, Black 3. Qi: Black can play at 2. The dump page says **This problem is unsolved** and has no solution HTML. Live SL still says unsolved.
- **Why checkable:** Read the unsolved line and HolIgor’s snapback-variation sentence.
- **Notes:** No solution page in the dump.

### Snapback Problem 24: Black 1 snapback captures three; capturing two does not reduce White’s liberties

- **Page:** [SnapbackProblem24](https://senseis.xmp.net/?SnapbackProblem24) and `/Solution`
- **Claim:** Beginner capturing race. Black 1 takes one White liberty and sets up a snapback; if White captures at `a`, Black captures three stones. White is one liberty behind and loses the race. Failure: capturing the two White stones does not reduce White’s liberties and Black loses the race.
- **Why checkable:** Read the capture-three sentence. `tests/test_snapback_workshop_remainder.py` plays Black 1, White at `a` capturing one Black stone, and Black’s recapture of three; the failure capture of two leaves the remaining White group with the same three liberties.
- **Notes:** Snapback, not ko.

### Snapback Problem 25: dump solution page is a diagram plus Dieter’s name only

- **Page:** [SnapbackProblem25](https://senseis.xmp.net/?SnapbackProblem25) and `/Solution`
- **Claim:** Advanced; White first. The problem page has a Solution link. The solution page shows one diagram captioned White first and the name Dieter, with no further prose.
- **Why checkable:** Open the dump solution HTML and confirm the only body text is Dieter.
- **Notes:** Diagram-only solution.

### Snapback Problem 26: solution caption is “Simple snapback”

- **Page:** [SnapbackProblem26](https://senseis.xmp.net/?SnapbackProblem26) and `/Solution`
- **Claim:** Advanced; Black to play; “Variation on a known theme.” The solution page is a single diagram captioned **Simple snapback**, with no further prose. The dump SGF sequence is Black, White, Black, White, Black; White can then take one Black stone and is left with one liberty; Black retakes seven White stones.
- **Why checkable:** Read the Simple snapback caption. The remainder test plays that sequence and the seven-stone recapture.
- **Notes:** Immediate recapture is legal on this board.

### Snapback Problem 27: first-line snapback; exhaustive search finds Black 1; difficulty disputed

- **Page:** [SnapbackProblem27](https://senseis.xmp.net/?SnapbackProblem27) and `/Solution`
- **Claim:** Advanced; Black first. Charles: not hard for a computer. Bill: about 2-kyu, with two of three points about 5-kyu; later he maps 5-kyu IGS to about 3-kyu Maeda. Alex Weldon solved it in about a minute. kishi, self-described 25 kyu, also solved it quickly. Solution: first-line snapback variation. Black 1 kills some White stones and lives in all variations.
- **Why checkable:** Read the first-line snapback sentence and Bill’s 2-kyu sentence.
- **Notes:** Difficulty debate, not a liberty count.

### Snapback Problem 28: White can tenuki; White 2 saves four White stones and captures four Black stones

- **Page:** [SnapbackProblem28](https://senseis.xmp.net/?SnapbackProblem28) and `/Solution`
- **Claim:** Black 1 threatens to cut White with the `a`/`b`/`c` sequence. Solution caption Tenuki: White 2 threatens to save four White stones and capture four Black stones, so Black 3 would harm Black. White can play elsewhere.
- **Why checkable:** Read the four-and-four sentence and the play-elsewhere sentence.
- **Notes:** Advanced.

### Snapback Problem 29: White 1 is first; four corner Black stones have two liberties; White 5 is snapback

- **Page:** [SnapbackProblem29](https://senseis.xmp.net/?SnapbackProblem29), `/Solution`, `/Attempts`, `/Discussion`
- **Claim:** White first. White 1 is first, otherwise Black at that point makes two eyes. If Black 2 connects, White 3 cuts; the four corner Black stones have only two liberties. If Black 4 ataris, White 5 is a snapback and Black has only one eye. White 3 to White 5 also works but is suboptimal. Another Black 2 line: White 3 leaves Black with double shortage of liberties. Attempts: unkx80 says White cannot stop Black saving the right half; the snapback line is better. Shaydwyrm extended the right side so `b` is not the board edge and capture there is not a ko. Discussion: Bill would add a Black stone so White 1 is clearly not best.
- **Why checkable:** Read the two-liberties sentence and the White-5-snapback sentence.
- **Notes:** The attempts page explicitly distinguishes snapback from ko by keeping `b` off the edge.

### Snapback Problem 30 is an alias of CapturingRaceExercise12

- **Page:** [SnapbackProblem30](https://senseis.xmp.net/?SnapbackProblem30)
- **Claim:** PageType Alias, Advanced. The dump body is only `CapturingRaceExercise12`.
- **Why checkable:** Read the alias body.
- **Notes:** Not re-solved here; Batch 20 already recorded the alias.

### Snapback Problem 31: the snapback is worth 4 points; the local correction is 1 point better; tenuki costs 1.5 gote

- **Page:** [SnapbackProblem31](https://senseis.xmp.net/?SnapbackProblem31) and `/Solution`
- **Claim:** Black 1 in a library game showed a lack of snapback practice. White 2 creates a 4-point miai threat of snapback with White 3. Correct local Black 1 saves two stones; Black is 1 point better off than in the first diagram. Later Black 5 and White 6 are 1-point miai. Tenuki: White 1–3 gains 1.5 points in gote. Carcer asked whether the snapback is 0. Bill: the snapback is worth 4 points. If White captures the 3 Black stones she gets 8 points in gote; before the snapback White can claim 4 of those points.
- **Why checkable:** Read Bill’s 4-point and 8-point sentences and the 1.5-point tenuki sentence.
- **Notes:** 8−4=4 matches Bill’s snapback value.

### Snapback Problem 32 is an alias of RTGProblem10

- **Page:** [SnapbackProblem32](https://senseis.xmp.net/?SnapbackProblem32)
- **Claim:** PageType Alias. The dump body is only `RTGProblem10`.
- **Why checkable:** Read the alias body.
- **Notes:** Not re-solved here.

### Snapback Problem 33 is unsolved; getting out is typically worth 7 or more versus 5 or 6 for life

- **Page:** [SnapbackProblem33](https://senseis.xmp.net/?SnapbackProblem33) and `/Attempt`
- **Claim:** Intermediate yose; White first. HolIgor saw it in a pro versus 2-dan game, White won by 0.5, and is unsure White was 100% correct. The dump says **This problem is unsolved**. Bill: much depends on the rest of the board and ko threats. One Black 8–White 9 line is 3-point sente. Black 4 and White 5 are mistakes. White 1 then Black 2, White 3–5 kills by damezumari. JoelR asked whether the first diagram is gote seki. Bill: life is not necessarily better than seki; getting out on the right is typically worth 7 points or more, versus 5 or 6 for life. Live SL still says unsolved.
- **Why checkable:** Read the unsolved line and Bill’s 7 / 5-or-6 sentence.
- **Notes:** No solution HTML. Ko-threat dependence is explicit; no ko-rule test.

### Snapback Problem 34: the snapback saves the marked stones; connecting loses the capturing race

- **Page:** [SnapbackProblem34](https://senseis.xmp.net/?SnapbackProblem34) and `/Solution`
- **Claim:** How to save the marked stones? From goproblems.com problem 2862. JoelR: here is the snapback; if Black 2 at White 3, then Black 3 at White 2 captures more stones. Karl Knechtel: if Black connects the 3 stones instead, White gives atari and Black loses the semeai.
- **Why checkable:** Read the snapback sentence and the loses-semeai sentence.
- **Notes:** Intermediate.

### Snapback Problem 35: the snapback does not capture immediately; it obtains a cut

- **Page:** [SnapbackProblem35](https://senseis.xmp.net/?SnapbackProblem35), `/Solution`, `/Attempts`
- **Claim:** Beginner; White to play. The snapback does not capture immediately; it is used to obtain a cut. Solution page is diagram-only. Attempts: Hikaru79’s first line fails; after White 5 connects, White 7 leaves a false eye and the group cut off. unkx80: Yeah.
- **Why checkable:** Read the does-not-capture-immediately sentence and the false-eye sentence.
- **Notes:** Delayed snapback used as a cutting tesuji.

### Snapback Problem 36: Black 1 is forced; 5 at 3 is the snapback kill

- **Page:** [SnapbackProblem36](https://senseis.xmp.net/?SnapbackProblem36) and `/Solution`
- **Claim:** Black first to kill. Black 1 is forced; White at 1 would give life. After that White is dead. White 2, Black 3, White 4, Black 5 shows the snapback kill, with 5 at 3.
- **Why checkable:** Read the 5-at-3 caption. The remainder test plays that sequence: White takes two, then one, and Black retakes six.
- **Notes:** Immediate recapture is legal on this board.

### Snapback Problem 37: Black 3 gets two eyes; Black 3 at `a` lets White 4 at `b` kill

- **Page:** [SnapbackProblem37](https://senseis.xmp.net/?SnapbackProblem37) and `/Solution`
- **Claim:** Beginner; Black first. Black 3 gets two eyes. If Black 3 at `a`, White 4 at `b` kills Black.
- **Why checkable:** Read the two-eyes sentence and the `a`/`b` kill sentence.
- **Notes:** Short solution page.

### Snapback Problem 38: White 6 at `a` snapbacks; then both sides are in atari and White is dead

- **Page:** [SnapbackProblem38](https://senseis.xmp.net/?SnapbackProblem38) and `/Solution`
- **Claim:** Black 1 is forced; if White plays there the stones live. White 4 either at `a` or `b`. After the next diagram, White 6 at `a` gives snapback at Black 5, so White 6 at `b`. Then both sides are in atari and trying to kill the offending stone will snap back. White is dead.
- **Why checkable:** Read the White-6-at-`a` snapback sentence and the both-sides-in-atari sentence.
- **Notes:** Intermediate.

### Snapback Problem 39: `a` was seki; White 2 was wrong; Black 1 double atari then snapback

- **Page:** [SnapbackProblem39](https://senseis.xmp.net/?SnapbackProblem39), `/Solution`, `/Discussion`
- **Claim:** HolIgor: Black played 1; `a` produced seki; White 2 was tempting and wrong. Show how Black wins. ProtoDeuteric: Black 1 double-ataris the E19 group and the F18 group; White 2 captures E18 and puts the D17 group in atari; Black 3 completes the snapback. Discussion: Charles asks whether White 2 was at `b`; HolIgor thanks him.
- **Why checkable:** Read the seki-at-`a` sentence and the double-atari / snapback sentences.
- **Notes:** Beginner. Coordinates E19 / F18 / E18 / D17 are SL’s labels.

### Snapback Problem 40: 200 Endgame Problems set 2 number 52; the book omits White 2 and the snapback refutation

- **Page:** [SnapbackProblem40](https://senseis.xmp.net/?SnapbackProblem40) and `/Solution`
- **Claim:** Intermediate. Problem 52 of the second, more difficult set in *200 Endgame Problems*. The two marked stones cannot be rescued but can be used in a tesuji. Correct endgame move is Black 1. The White 2 defence is not given in the book; the refutation is the snapback set up by Black 5, capturing with a snapback at Black 3. Alternate variation: otherwise Black connects due to shortage of liberties.
- **Why checkable:** Read the problem-52 citation and the White-2-not-in-the-book sentence.
- **Notes:** ilan’s commentary.

### Snapback Problem 41: move order matters; Black captures three inside or two at the bottom in snapback

- **Page:** [SnapbackProblem41](https://senseis.xmp.net/?SnapbackProblem41) and `/Solution`
- **Claim:** Hint: the move order is important. Dump shows `/ Attempts ?` with no surviving attempts HTML. fractic: Black starts with Black 1; if White 2 she cannot save all her stones; after Black 5 Black either captures the three White stones inside or the two at the bottom in a snapback. White cannot play at `a` because of snapback. Iz’s sente line fails: Bill says Black captures three White stones at 5 and has two eyes. Iz: this is double snapback.
- **Why checkable:** Read the move-order hint and the three-inside / two-at-the-bottom sentence.
- **Notes:** DoubleSnapback cites this as a classical solution diagram that is not itself a double snapback, because only one Black stone is in atari. Live SL still prints the move-order hint.

### Double snapback joins two snapbacks; crossed versus parallel; Problem 41 is not one

- **Page:** [DoubleSnapback](https://senseis.xmp.net/?DoubleSnapback) and subpages
- **Claim:** Intermediate tesuji. Chinese 双倒扑. Dump Japanese and Korean are `-`. A double snapback is when two separate snapbacks are joined. Feldmann’s bestiary gives another type; crossed or parallel may distinguish them. A third diagram is Malcolm’s “not a double snapback”: two circled White chains in atari and a snapback on the circled Black stone, but only one Black stone is in atari; that diagram is Snapback Problem 41. Five 1980 WeiQi problems, Black sente in all. Solution1–3 are `?`. `attempts0` and Attempts 5 have no content. Problem 1 attempt: White cannot play `a` or `b` because Black retakes. Problem 4 solution: the double snapback is Black 9; any reordering fails; wrong order at Black 1, 3, or 5 lets White prevent it. unkx80: leaving it alone after Black 5, the swing is 10 points. Solution 5: White cannot connect with 6 because 7 makes a double snapback. Live SL later added Japanese 両ウッテガエシ, Korean 양환격, and a sixth problem from Xuanxuan Qijing.
- **Why checkable:** Read the two-separate-snapbacks sentence and the only-one-black-stone-in-atari sentence. The remainder test: each marked Black stone has one liberty; White’s capture of either leaves eight White stones with one liberty; Black retakes eight.
- **Notes:** Immediate recapture is legal. Live extras are later than the 2009 dump.

### Move one space further: if White `a`, Black captures three; the endgame vulgar move loses two points

- **Page:** [MoveOneSpaceFurtherWithSnapback](https://senseis.xmp.net/?MoveOneSpaceFurtherWithSnapback) and `/Discussion`
- **Claim:** Tesuji path after DoubleSnapback. Black to play and kill after the circled White stone. If White `a`, Black captures three stones with snapback. Black 1 uses snapback to move one space further. Otherwise White lives. unkx80: the technique also applies to endgame. Endgame solution notes the snapback of Black 3. Black 3 on the inferior diagram loses two points. Discussion original problem: if White `a`, Black captures **five** stones; Mef asks whether White can force the snapback into a ko with White 2. Live SL adds the motto sentence and says Black 1 ruins White’s second eye.
- **Why checkable:** Read the dump capture-three sentence and the loses-two-points sentence. The remainder test plays Black 1, White at `a` capturing one, and Black’s recapture of three.
- **Notes:** Dump killing diagram says three; discussion’s original-problem caption says five. Ko question on the discussion page is unanswered in the dump; no ko-rule test.

### Remaining unread pages after Batch 21

The named Snapback Workshop remainder 17–41, `DoubleSnapback`, and `MoveOneSpaceFurtherWithSnapback` are now read. Still thin or missing as dump HTML: Problem 0 solution; Problem 23 and 33 solutions; DoubleSnapback Solution1–3; Problem 41 Attempts. Live DoubleSnapback has a later Problem 6 that the 2009 dump does not. Humour pages were not in this batch.

## High-value pages still not fully folded after Batch 21

Batch 21 read Snapback Problems 17–41, DoubleSnapback, and MoveOneSpaceFurtherWithSnapback. Named remainder from Batch 20 is closed except dump-missing solution pages listed above.

## Batch 21 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: SnapbackProblem17–41 and surviving solution/attempts/discussion subpages; DoubleSnapback and attempts/solution subpages; MoveOneSpaceFurtherWithSnapback and Discussion
- Batches 1–20 prefix sha256 before this append: `41a2cefc19386b5a03467dfbd59e89b403401e84faed27334f0c499a33a5e4c4`
- New checkable findings this batch: 27


## Batch 22 — throw-in, crane’s nest, sending two/three, and shortage exercises

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 21 closed the named Snapback Workshop remainder except dump-missing solution pages. This scan found remaining thin high-value pages that earlier batches only cited in passing: `ThrowIn` and its aliases, `ThrowInKo`, `ThrowInOrNot`, `ThrowInUnderThree`, `SecondLessonInThrowins`, `CranesNestTesuji`, `ConnectAndDie`, `Oiotoshi/Discussion`, `SendingTwoReturningOne`, `SendingThreeReturningOne`, the shortage-of-liberties exercises, and `CaptureThreeRecaptureOne`. Batches 1–21 above are unchanged. This batch adds **20** checkable findings.

Pages read in full: `ThrowIn`, aliases `ThrowIns`, `ThrowsIn`, `HoriKomi`; `ThrowInKo`; `ThrowInOrNot`; `ThrowInUnderThree`; `SecondLessonInThrowins` plus `/Solution` and `/Attempts`; `CranesNest` (alias) and `CranesNestTesuji`; `ConnectAndDie` (alias of `Oiotoshi`); `Oiotoshi` re-read and `Oiotoshi/Discussion`; `SendingTwoReturningOne`; `SendingThreeReturningOne` plus `/Discussion`; `ShortageOfLibertiesExercises`, `ShortageOfLibertiesExercise1`, `ShortageOfLibertiesExercise2` plus `/Solution`; `CaptureThreeRecaptureOne`; `SendTwoReturnOneWatari`. Diagram SGFs were converted to ASCII and the checkable capture lines were played on `Board.play`.

### Throw-in is a sacrifice at the connection point; it is not nakade

- **Page:** [ThrowIn](https://senseis.xmp.net/?ThrowIn); aliases `ThrowIns`, `ThrowsIn`, `HoriKomi`
- **Claim:** Beginner tesuji. Chinese 扑. Japanese *hōrikomi* / *uchikaki*. Korean 먹여 치기. A throw-in is a sacrifice stone played at the point where the enemy wants to connect, giving rise to a false eye, shortage of liberties, snapback, oiotoshi, or squeeze. The expression *feed* is also used. A throw-in is different from a nakade: nakade is a play inside a real eye; a throw-in makes or maintains a false eye. Paths: Tesuji, GiveMeLiberties, AspectsOfSacrifice. `ThrowIns`, `ThrowsIn`, and `HoriKomi` are alias pages of `ThrowIn`.
- **Why checkable:** Read the nakade contrast and confirm the three alias pages.
- **Notes:** Batch 1 cited ThrowIn only as related to Oiotoshi. Snapback already recorded that throw-in is a common way to create snapback.

### Throw-in Example 1: grabbing an extra point is a mistake; the eye stays false

- **Page:** [ThrowIn](https://senseis.xmp.net/?ThrowIn) Example 1; SGF `2e505216f87055573d92b13a50937c00`
- **Claim:** White’s throw-in, trying to grab an extra point, is a mistake. Black can throw in, and the eye here is false. Even if White takes at `a`, Black does not have to respond, because the eye will never become real. Playing at the marked life point would have been life.
- **Why checkable:** Play White at the extra point, Black’s throw-in, and White’s capture at `a`. The throw-in point is empty again and the surrounding White stones still have no real eye.
- **Notes:** The remainder test plays that three-move line.

### Throw-in Example 2: the throw-in removes the eye White could have made

- **Page:** [ThrowIn](https://senseis.xmp.net/?ThrowIn) Example 2; SGF `36b1df38c3331fa980bfb24fd9189b89`
- **Claim:** A throw-in is used to remove the eye which White could have made here. Sequence: Black throw-in, White captures, Black fills.
- **Why checkable:** After Black 1, White 2, Black 3, the connected White group has one liberty.
- **Notes:** The remainder test plays that sequence and checks the one-liberty group.

### Throw-in Example 3: connect-and-die lets White capture the Black stones

- **Page:** [ThrowIn](https://senseis.xmp.net/?ThrowIn) Example 3; SGF `0b68d848c4fd10228aa3b584b298e2d0`
- **Claim:** The throw-in is commonly used to reduce the opponent’s liberties. In this example it allows White to capture some Black stones in a connect-and-die. Caption: Connect-and-die (B4 at W1).
- **Why checkable:** Play White 1, Black 2, White 3, Black 4 at White 1, White connects. The connected Black group then has one liberty; White’s capture removes nine Black stones.
- **Notes:** Immediate recapture of a single stone is not this diagram’s point. The test does not require a ko-recapture ban.

### Throw-in ko: picnic versus sente; like a 10,000-year ko; sending three returning one

- **Page:** [ThrowInKo](https://senseis.xmp.net/?ThrowInKo)
- **Claim:** Beginner. In the endgame Black can start a ko here, likely profitable as a picnic ko from Black’s standpoint. Continuation: Black throw-in, White takes, Black plays again, White cannot connect and must start the ko. Black’s ko victory has a substantial follow-up at `a`. Simply filling makes the area all neutral points. Charles: like a 10,000-year ko, because whoever makes the ko, the opponent takes it first, and one player can make seki. Black can change his mind about the seki and make a ko by sacrificing three stones; see Sending Three Returning One. Bill: whether this is a picnic ko is debatable; it is a sente ko, and Black’s winning with sente gains nothing. Charles later treats sente ko as an extreme case of picnic ko. After White wins the throw-in ko, Bill asks whether the hotter follow-up makes it a picnic ko for Black, then notes Black may lose the second throw-in stone, so it may be a picnic ko for White.
- **Why checkable:** Read the picnic / sente dispute, the 10,000-year comparison, and the sacrifice-three sentence. Play Black’s throw-in and White’s capture on the first diagram.
- **Notes:** Terminology plus a ko start. No ko-rule test: after White takes, Black’s immediate replay on the dump diagram is suicide on this board.

### Throw-in or not: difference game says the simple atari is correct

- **Page:** [ThrowInOrNot](https://senseis.xmp.net/?ThrowInOrNot)
- **Claim:** Advanced. The question arose on Oiotoshi/Discussion: should Black throw in before an atari? Difference game: Black merely plays the atari; White starts with the throw-in. Black first takes the ko; even if White wins the ko, Black wins by 1 because of White’s captured stone. White first: White’s best play wins 4 stones; Black throws in and catches up; Black can stay even by copying White’s plays. Black to play wins the difference game; White to play does not. Playing the atari without the throw-in first is correct. The only possible exceptions require a ko somewhere else. Bill Spight.
- **Why checkable:** Read the win-by-1 sentence, the win-4-stones sentence, and the atari-without-throw-in conclusion.
- **Notes:** Evaluation commentary. Cites copying plays / manego.

### Throw-in under three is an application of oiotoshi

- **Page:** [ThrowInUnderThree](https://senseis.xmp.net/?ThrowInUnderThree)
- **Claim:** Two diagram-only examples titled “Throw in under three”. The page states that ThrowInUnderThree is an application of Oiotoshi. ThrowIn lists this page under See also.
- **Why checkable:** Example 2: Black’s throw-in leaves the White group with one liberty; Black’s capture removes six White stones. Example 1: after the throw-in, White connecting on the side leaves that White group with one liberty.
- **Notes:** The remainder tests play both dump diagrams.

### Second lesson in throw-ins: sometimes the throw-in is wrong; peep instead

- **Page:** [SecondLessonInThrowins](https://senseis.xmp.net/?SecondLessonInThrowins), `/Solution`, `/Attempts`
- **Claim:** Black plays and White dies. Liping Huang Problem Series Volume 1, elementary problem 10. Eric Osman: the first lesson is when to play a throw-in; the second lesson is that sometimes the throw-in is wrong. After Black 1 and White 2, a throw-in at `a` fails: White then has `a` or `b`. The correct next move is a peep. Attempts: PurpleHaze’s four failed lines; a later question whether Black’s hane at `a` lets White live at `b`; unkx80 agrees.
- **Why checkable:** Read the second-lesson sentence and the peep-instead sentence. Play the failed throw-in line and the peep line on the dump SGFs.
- **Notes:** The remainder test plays both lines. After the failed throw-in, White still has two saving points.

### Crane’s nest is the classic oiotoshi for fleeing stones; White 2 is tesuji

- **Page:** [CranesNestTesuji](https://senseis.xmp.net/?CranesNestTesuji); alias [CraneSNest](https://senseis.xmp.net/?CraneSNest)
- **Claim:** Beginner. Chinese 乌龟不出头. Japanese *tsuru no sugomori*. Used to capture fleeing stones. White to capture: Black has just played to connect three stones on the left with the centre; White 2 is tesuji. Proverbs: play on the point of symmetry; play at the centre of three stones. A four-stone variation exists. Crane’s nest is an example of oiotoshi. Gokyo Shumyo section 5 problems 25–32. `CraneSNest` is an alias. Problem 1 and 2 solutions: Black is dead; the other first points let Black escape; snapback is named on the useless lines.
- **Why checkable:** Play Black 1 and White 2 on the dump diagram, then the printed continuation. White’s capture at the remaining liberty removes six Black stones.
- **Notes:** Batch 1 named Crane’s Nest as the classic oiotoshi instance and did not read this page. Immediate recapture is legal; the test does not require a ko ban.

### Connect and die is an alias of Oiotoshi

- **Page:** [ConnectAndDie](https://senseis.xmp.net/?ConnectAndDie)
- **Claim:** The dump page is an alias of `Oiotoshi`, on the GiveMeLiberties path between TheEmptyTriangleIsBad and Oshitsubushi.
- **Why checkable:** Confirm the alias page type.
- **Notes:** Batch 1 already distinguished oiotoshi from the shortage-only connect-and-die special case.

### Oiotoshi discussion: premature throw-in is worse than zokusuji; simple atari is better

- **Page:** [Oiotoshi/Discussion](https://senseis.xmp.net/?Oiotoshi/Discussion)
- **Claim:** unkx80 moved a lengthy discussion from the parent page. Example 4 modified from *The Second Book of Go*: if White runs, Black ataris again and the whole group falls; White should connect. Jan’s second oiotoshi is disputed. Bill: the play is premature and requires the atari below. Alain: premature, almost nothing; White should connect at `a`. Bill’s normal play: after the atari, White’s correct response; otherwise Black can throw in. Then two points are miai; Black can count 1/3 point in the ko. Black’s fill error loses 1 point for the throw-in and does not have 1/3 in ko, giving away 1 1/3 points. Bill: the throw-in is worse than zokusuji. Bob Myers: this is no ko; Black simply ataris to the right. Bill: no case where a Black throw-in is better than the simple atari, except perhaps as a losing ko threat. See Throw In or Not.
- **Why checkable:** Read the premature sentence, the 1/3 and 1 1/3 counts, and the simple-atari conclusion.
- **Notes:** Batch 1 folded the Oiotoshi parent examples. This discussion was still unread.

### Sending two, returning one is capture-two after self-atari; the cycle restores the board

- **Page:** [SendingTwoReturningOne](https://senseis.xmp.net/?SendingTwoReturningOne)
- **Claim:** Beginner. Special case of capture two, recapture one where one player sends two stones to be captured by putting them into self-atari before recapturing one. Corner seki diagram. Black can play the sending line. Under area scoring it costs nothing; under territory scoring Black loses a point. Without some superko rule the 4×3 game would not end. Pauli: area scoring has the problem. Territory: White would give up the board after enough prisoners, about 26. After suicide, play continues and Black is forced to pass. Charles’s dead-White example: White `a` is a threat; unkx80 says it is direct atari; Charles adds that another external liberty would threaten seki. Superko prevents indefinite repetition. See also Capture two recapture one, Sending three returning one, Send two return one watari.
- **Why checkable:** Play Black’s self-atari, White’s capture of two, and Black’s recapture of one. The board restores. The test does not add a superko or ko ban.
- **Notes:** `Board.play` allows the restoring recapture. That is the dump cycle, not a request to implement superko.

### Sending three, returning one looks like seki; Black makes a throw-in ko

- **Page:** [SendingThreeReturningOne](https://senseis.xmp.net/?SendingThreeReturningOne) and `/Discussion`
- **Claim:** Beginner. Chinese 打三还一. Unusual situation similar to sending two, returning one. The position looks like seki, but Black can make a throw-in ko. Black first sacrifices three stones, then captures White’s stone. After White’s pass, Black throws in for a two-stage ko. White cannot prevent the ko by playing the other point, because that makes a dead shape. Repeating the cycle restores the original position if the rules allow it. Area scoring without superko, including Ing, has a problem; Ing probably classifies this as disturbing ko. Territory scoring that ends on consecutive passes could continue indefinitely if the players collude. Spight rules stop play when the same player passes a second time in the same position. Discussion: two superko positions; under area scoring Black prefers position 2, one extra point. Wilton Kee: Spight rules might be unfair; Bill: Black can choose which position play ends on.
- **Why checkable:** Play Black’s send of three and capture of one. White’s three Black stones come off; Black’s recapture takes one White stone. Read the two-stage-ko sentence and the discussion’s one-extra-point sentence.
- **Notes:** Distinct from Sending Three Returning Two, already folded in Batch 1 as a five-play cycle.

### Shortage of liberties exercises: index plus two problems

- **Page:** [ShortageOfLibertiesExercises](https://senseis.xmp.net/?ShortageOfLibertiesExercises)
- **Claim:** Index page. Lists Shortage of liberties exercise 1, Shortage of liberties Exercise 2, and Kyu exercise 107. Referenced by ShortageOfLiberties.
- **Why checkable:** Confirm the three listed links.
- **Notes:** Kyu exercise 107 was not opened in this batch.

### Shortage exercise 1: the alleged erratum is itself an erratum; White is in self-atari

- **Page:** [ShortageOfLibertiesExercise1](https://senseis.xmp.net/?ShortageOfLibertiesExercise1)
- **Claim:** Based on 1001 Life and Death Problems, page 169, problem 693. First posted as an alleged erratum. Black 1 is the vital point of White’s eye shape. White’s sacrifice at 4 was claimed to put Black in shortage of liberties, after which White 6 threatens two or four Black stones and two eyes. The alleged erratum is an erratum in itself: White 4 placed the entire White group in self-atari, so Black can capture the entire White group. White suffers from shortage of liberties because White cannot play the connecting point, not Black.
- **Why checkable:** Play the dump sequence through White 6. The White group has one liberty; Black’s capture removes every White stone.
- **Notes:** The remainder test plays that capture of the whole White group.

### Shortage exercise 2: double atari at `a` is inferior; capture everything

- **Page:** [ShortageOfLibertiesExercise2](https://senseis.xmp.net/?ShortageOfLibertiesExercise2) and `/Solution`
- **Claim:** Intermediate. Capture everything. Black `a` is double atari, but Black can do better. Solution: Black gives atari and this captures three stones. If White tries to save them, Black continues. White cannot play at 6 because of shortage of liberties / auto-atari. If White plays the other point, the White group is cut off and has only one eye. White’s minimizing line, the worse-than-3 claim, the wrong-cut variation, and a further variation are also printed. Dieter.
- **Why checkable:** On the start diagram, Black at `a` puts two White groups in atari and captures nothing immediately. After Black 1 on the solution diagram, White’s two-stone group has one liberty. After Black 3, White’s connecting play at 6 is legal on this board but leaves that group with one liberty.
- **Notes:** The dump solution says White cannot play at 6 because of shortage. On this board the play is legal and leaves one liberty, which is the shortage fact the test records. No ko ban.

### Capture three, recapture one is not a ko; unlike capture two, an eye remains possible

- **Page:** [CaptureThreeRecaptureOne](https://senseis.xmp.net/?CaptureThreeRecaptureOne)
- **Claim:** Beginner. Chinese 打三还一. Similar to capture two, recapture one. Captures three stones. Black can play immediately and recapture a stone. This is not a ko. Unlike capture two, recapture one, White can make an eye at `a`. See capture three to make an eye. See also Sending three, returning one.
- **Why checkable:** Play White’s capture of three and Black’s immediate recapture of one. The board does not restore. Point `a` is empty after the recapture.
- **Notes:** Immediate recapture is legal. The test does not require a ko-recapture ban. CaptureThreeToMakeAnEye remains unread.

### Send two return one watari depends on who is komaster

- **Page:** [SendTwoReturnOneWatari](https://senseis.xmp.net/?SendTwoReturnOneWatari)
- **Claim:** kb: this shape is mentioned at NamelessTesuji; common with beginners. If Black fills, it depends on who is komaster. One White line fails. White tries a ko; the tesuji is named; White cannot connect because of oiotoshi. White failure: the play threatens all the side Black stones. If White is komaster, White should send two and let Black return one, then block on the side. If Black is komaster, White should play the other way. Two further failure diagrams.
- **Why checkable:** Read the komaster split and the send-two / return-one sentence.
- **Notes:** Ko commentary. No ko-rule test.

### Remaining unread pages after Batch 22

This batch folded the throw-in family named above, crane’s nest, sending two/three, the two shortage exercises, and capture three recapture one. Still thin or missing: Snapback Problem 0/23/33 solutions; DoubleSnapback Solution1–3; Problem 41 Attempts; `KyuExercise107`; `CaptureThreeToMakeAnEye`; `TripleKo`; `EternalLife`; `KoFighting`; `NakadeExample1`–`3`; `SqueezeTesuji`; `Geta` / `Net`; ladder exercise pages. Humour pages were not in this batch.

## High-value pages still not fully folded after Batch 22

Batch 22 read the throw-in family, crane’s nest, sending two/three returning one, shortage exercises 1–2, and capture three recapture one. Still available: `CaptureThreeToMakeAnEye`, `TripleKo`, `EternalLife`, `KoFighting`, nakade examples, `SqueezeTesuji`, `Geta`/`Net`, and ladder pages.

## Batch 22 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: ThrowIn and aliases ThrowIns / ThrowsIn / HoriKomi; ThrowInKo; ThrowInOrNot; ThrowInUnderThree; SecondLessonInThrowins and Solution / Attempts; CranesNest and CranesNestTesuji; ConnectAndDie; Oiotoshi re-read and Discussion; SendingTwoReturningOne; SendingThreeReturningOne and Discussion; ShortageOfLibertiesExercises; ShortageOfLibertiesExercise1; ShortageOfLibertiesExercise2 and Solution; CaptureThreeRecaptureOne; SendTwoReturnOneWatari
- Batches 1–21 prefix sha256 before this append: `d09e119137c8d2980fe83c39a08dbce821add70c64aac2fe5cd317af2910b963`
- New checkable findings this batch: 20


## Batch 23 — capture three to make an eye, triple ko, eternal life, ko fighting, nakade examples, squeeze, net, ladders

`NEXT_TASKS.md` on `origin/grok-honinbo` is still Round 6. No Round 7 heading and no `NEW_ASSIGNMENT` exist. Batch 22 left the named thin pages `CaptureThreeToMakeAnEye`, `TripleKo`, `EternalLife`, `KoFighting`, `NakadeExample1`–`3`, `SqueezeTesuji`, `Geta` / `Net`, and the ladder exercise pages. This batch reads those pages in full, plus the immediate aliases and the unread `KoFighting` path children. Batches 1–22 above are unchanged. This batch adds **28** checkable findings.

Pages read in full: `CaptureThreeToMakeAnEye` and aliases `CaptureThreeToGetAnEye` / `CapturesThreeToMakeAnEye`; `TripleKo` and `/Discussion`; `EternalLife`; `EternalKo`; `KoFighting`; `BasicsOnKos`; `BasicKoFightExample`; `KoThreatEvaluation`; `KoPreparation`; `AnExampleOfRemovingALocalThreat`; `NakadeExample1`; `NakadeExample2` and `/Discussion`; `NakadeExample3`; `SqueezeTesuji` and `/Discussion`; aliases `Squeeze`; `SqueezeTesujiInAction1`; `SqueezeTesujiInAction2`; `SqueezeTesujiInJoseki`; `Net` and aliases `Geta` / `Nets`; `NetExample1`; `NetExample2`; `NetExample9`; `NetVersusLadder`; alias `NetsAreBetterThanLadders`; `GetaEtymology`; `Ladder` and aliases `Ladders`; `Ladder/Example`; `Ladder/ReadingTechniques`; `LadderExercises`; `BasicLadderExercise1` and `/Solution`; `LadderExercise1`–`6` and surviving `/Solution` pages; `LadderExercise1/Attempts`; `LadderExercise4b` and `/Attempts`; `LadderAndNet`; `KyuExercise107` and `/Solution`. Diagram SGFs were converted to ASCII and the checkable capture lines were played on `Board.play`.

### Capture three to make an eye is a proverb with named exceptions

- **Page:** [CaptureThreeToMakeAnEye](https://senseis.xmp.net/?CaptureThreeToMakeAnEye); aliases `CaptureThreeToGetAnEye`, `CapturesThreeToMakeAnEye`
- **Claim:** Beginner proverb on the EyesCollection and GoProverbs paths. Capturing three stones suffices to make an eye, at the edge and away from the edge. The page then prints exceptions, a heuristic using points `a` and `b`, and a related page Capture two recapture one. `CaptureThreeToGetAnEye` is an alias.
- **Why checkable:** Read the proverb sentence, the exception heading, and confirm the alias page type.
- **Notes:** Batch 22 left this page unread after CaptureThreeRecaptureOne.

### Edge capture of three still makes an eye after a Black throw-in

- **Page:** [CaptureThreeToMakeAnEye](https://senseis.xmp.net/?CaptureThreeToMakeAnEye) edge diagrams; SGFs `7fc95c270431fcb62446e4d2448542b1`, `04220c5a753e227faf8d3cc66ed4ae12`
- **Claim:** An example at the edge of the board. When White captures at 1, three Black stones come off. Even when Black throws in with 2, White can make a second eye with 3.
- **Why checkable:** Play White’s capture of three. Then play Black’s throw-in and White 3. White 3 captures the throw-in stone, and the captured point is a liberty of the White group.
- **Notes:** The remainder test plays both lines. Immediate recapture is legal; the test does not require a ko ban.

### Centre capture of three also makes an eye

- **Page:** [CaptureThreeToMakeAnEye](https://senseis.xmp.net/?CaptureThreeToMakeAnEye) centre diagram; SGF `e37f9ed494f64920a35a4f58b7251d90`
- **Claim:** This works away from the edge, too. Capturing three White stones at 1 makes an eye, so Black lives.
- **Why checkable:** Play Black’s capture. Three White stones come off, and the three emptied points are liberties of the surrounding Black group.
- **Notes:** The remainder test plays that capture.

### Exception: capturing three can still leave a miai kill

- **Page:** [CaptureThreeToMakeAnEye](https://senseis.xmp.net/?CaptureThreeToMakeAnEye) first exception; SGFs `39317511fb937ac83302df271ca6d91e`, `c77ca909d04f66649fa2aff991d053ed`
- **Claim:** Despite capturing three Black stones, Black 2 kills. Points `a` and `b` are miai, so White dies. A second counter-example exists away from the side: Black captures three, White recaptures, and the eye around `a` is a false eye.
- **Why checkable:** Play White’s capture of three on the first exception. Read the miai sentence and the false-eye sentence.
- **Notes:** The kill after Black 2 is a life-and-death claim. The remainder test records the three-stone capture only.

### Heuristic: if White can occupy every `b` point after the capture, Black has no eye

- **Page:** [CaptureThreeToMakeAnEye](https://senseis.xmp.net/?CaptureThreeToMakeAnEye) heuristic diagrams
- **Claim:** Look at the position immediately after capturing. In each of the four cases, see whether Black can form an eye at either `a` point. If White can occupy all the `b` points after Black’s capture, then Black has no eye here. Diagrams cover corner, side, and centre.
- **Why checkable:** Read the heuristic sentence and confirm the four case captions.
- **Notes:** Shape heuristic, not a board-play test.

### Triple ko is three simultaneous kos; six takes restore the position

- **Page:** [TripleKo](https://senseis.xmp.net/?TripleKo)
- **Claim:** Intermediate. Chinese 三劫 / 三劫循环. Japanese 三コウ. Korean 삼패. Three kos `a`, `b`, and `c` are in play together. Black takes `a`, White takes `b`, Black takes `c`, White retakes `a`, Black retakes `b`, White retakes `c`, repeating the original position with the same player to play. Under the simple ko rule the cycle would go on forever. Traditionally a triple ko meant no result. Superko treats it like a regular ko. A simple ko plus a double-ko seki can behave like a triple ko. October 1998 Meijin game O Rissei–Cho Chikun ended without result. December 2005 Luo Xihe gave up a 23-stone group and later won by 7.5. Honinbo Sansa’s 1582 game was suspended; the next day Nobunaga was killed. From 1924-07-24 to 2007-06-30, Nihon Kiin professionals recorded 19 no-result games in 168,813 games, about 1 in 9000. 2007-06-28 Agon Cup Kono–Akiyama ended in no result from a quadruple ko.
- **Why checkable:** Play the six dump takes. Each take captures one stone, and the board restores. Read the 19 / 168,813 count.
- **Notes:** The remainder test plays the restoring cycle. `Board.play` allows the sixth retake. The test does not add superko.

### Triple ko discussion: cycle length six under PSK and SSK; Japanese no-result is by agreement

- **Page:** [TripleKo/Discussion](https://senseis.xmp.net/?TripleKo/Discussion)
- **Claim:** Positional superko forbids repeating a position. Situational superko forbids repeating a position with the same player to play. In the a/b/c example the cycle length is six under both. Japanese rules treat a prohibited repetition as no-result, not jigo, and Bob Myers adds that the no-result is pronounced only on agreement. Bill: the position is a triple ko regardless of who has the move. Jasiek: a basic ko plus a double-ko seki may have triple-ko behaviour without being a triple-ko shape.
- **Why checkable:** Read the cycle-length-six sentence and the no-result / agreement sentences.
- **Notes:** Rules commentary. No superko implementation.

### Eternal life is a repeating cycle; some rulesets void the game

- **Page:** [EternalLife](https://senseis.xmp.net/?EternalLife); alias `Chosei`
- **Claim:** Chinese 长生. Japanese 長生. Korean 장생. A cycle in which the board position repeats. Under some rule sets the game can become void. Superko and the Ing Ko Rule forbid the recurring sequence. The Chinese celebration verse is quoted as exaggeration. Initial position: the marked White stone makes a false eye. If White plays `a`, Black dies in a bulky five. Black sacrifices two stones. White must capture, otherwise Black takes four stones and makes life. Black takes back two White stones. White throws in and the first position returns. White can instead make seki. Strictly, the position after White 1 in the seki diagram is hyperactive, but it almost always becomes seki. A Sakata–Yamabe kado joseki could have led to chosei.
- **Why checkable:** Play Black’s sacrifice at `a`. The two Black stones have one liberty. White captures two. Black takes two White stones. White’s throw-in restores the start board.
- **Notes:** The remainder test plays the restoring cycle. No superko is added.

### Eternal ko is an eternal-life variant that voided Rin–Komatsu 1993

- **Page:** [EternalKo](https://senseis.xmp.net/?EternalKo)
- **Claim:** Next page on SecondCourseOnKo after EternalLife. 1993-09-02 Rin Kaiho–Komatsu Hideki, Honinbo league game 2, was voided by an eternal-life variant involving a ko. Each side’s only remaining threat is local. White could capture the marked Black stone, but that ko White cannot win. Lin’s book ends the game Chosei mushobu. GoBase records no result and 1/2 point each. Filling `a` instead would have lost by half a point. Each side has 143 stones. Black counts 50, White 42; Black must add three stones and give 5.5 komi. Superko would need alternating external threats.
- **Why checkable:** Read the 143-stone count, the 50 / 42 counts, and the half-point sentence.
- **Notes:** EternalLife names Eternal ko as a variant. This page was still unread.

### Ko Fighting is the beginner path for ko-fights and ko threats

- **Page:** [KoFighting](https://senseis.xmp.net/?KoFighting); aliases `KoFight`, `KoFights`, `KoStrategy`
- **Claim:** Beginner path. Chinese 劫争. A ko cannot be recaptured straight away; if the ko has value, a ko-fight develops. Path contents: Basics on Kos, Ko threats - basic, Basic ko-fight example, Ko Threat Evaluation, Ko threat playing order, Lopsided kos, Finding a ko, Ko preparation, An example of removing a local threat. More at Second Course on Ko.
- **Why checkable:** Read the recapture sentence and the path list.
- **Notes:** KoThreatsBasic, KoThreatPlayingOrder, LopsidedKos, and FindingAKo were already folded in earlier batches.

### Basics on kos: winner gains, threat unanswered gains two plays, small kos may wait

- **Page:** [BasicsOnKos](https://senseis.xmp.net/?BasicsOnKos)
- **Claim:** Introductory, first page of the KoFighting path. Most ko situations are a trade: one player wins the ko, the other gets two moves in a row elsewhere. If the opponent starts a ko, you cannot retake immediately. The winner should gain life, death, or territory. A ko threat, if unanswered, lets you play two stones there. Compare threat value with ko value. It is possible to lose the game by trying too hard to win one ko. A small ko may be left unresolved.
- **Why checkable:** Read the two-moves-in-a-row sentence and the lose-the-game sentence.
- **Notes:** Terminology. The dump states the simple ko rule; this board still allows immediate recapture.

### Basic ko-fight example: the life ko is 27 points, 9 by miai counting

- **Page:** [BasicKoFightExample](https://senseis.xmp.net/?BasicKoFightExample)
- **Claim:** Intermediate. Black has just taken a White stone at `a`. Connecting lives. The group has two territory points, but if it dies White gains 25, so the ko difference is 27 points. That is 3 plays, each worth 9 by miai counting. White’s threat is worth 22; responding is 11 by miai counting. Bill: if Black fills and White lives, net 0; if Black answers and loses the ko, local loss 5, so an elsewhere move worth more than 5 is better. A local threat can capture two marked White stones. If White has no more threats, Black connects later. Bill’s later ko-fight: Black wins the ko and one elsewhere move; White gets three elsewhere moves. If those are worth about 7, White gains 14. Not fighting leaves White only 7.
- **Why checkable:** Read 25+2=27, 27/3=9, 22/2=11, and the 14 / 7 comparison.
- **Notes:** Arithmetic from the page. No ko-rule test.

### Ko threat evaluation: Bill’s K > H0 + M0 − T rule; books’ 2K/3 vs H is derived

- **Page:** [KoThreatEvaluation](https://senseis.xmp.net/?KoThreatEvaluation)
- **Claim:** Intermediate. Bill’s 1970s rule: K is the deiri difference of the ko; H and M are threat values; T is the miai value of the largest other play. If the opponent played H0, win the ko when K > H0 + M0 − T. With no own threat, win when K > H0 + T. Books say compare 2K/3 vs H. That advice assumes the ko is fought at ambient temperature K/3 = T and ignores remaining threats. Derivation: K vs H + T becomes K vs H + K/3, hence 2K/3 vs H. Each ko play is K/3; each threat play is H/2.
- **Why checkable:** Read the K > H0 + M0 − T inequality and the 2K/3 derivation.
- **Notes:** Formula page. No board test.

### Ko preparation can waste one threat to promote a larger later threat

- **Page:** [KoPreparation](https://senseis.xmp.net/?KoPreparation)
- **Claim:** Advanced. Takao Shinji–Xu Shuxiang, 2000-05-16. The exchange that looks like a wasted ko threat is ko preparation: the second threat in that area is bigger. White later interpolates a second preparation because the third threat is bigger than the second. Without preparation White has better shape, but only needed one threat if Black finishes the ko immediately.
- **Why checkable:** Read the promoting-a-ko-threat sentence.
- **Notes:** Game commentary.

### Remove a local double threat before starting the ko

- **Page:** [AnExampleOfRemovingALocalThreat](https://senseis.xmp.net/?AnExampleOfRemovingALocalThreat)
- **Claim:** White can win this fight only via the ko, being too short of liberties for a capturing race. Before first capturing the ko, White plays the preliminary move that makes Black answer at `a`. Playing at `a` immediately would reduce the size of the ko. Special case of removing double threats before starting the ko.
- **Why checkable:** Read the preliminary-move sentence and the reducing-the-ko sentence.
- **Notes:** Last page of the dump KoFighting path.

### Nakade example 1: cutting points make rectangular six killable

- **Page:** [NakadeExample1](https://senseis.xmp.net/?NakadeExample1)
- **Claim:** Normally rectangular six is alive, with 3 and `a` as miai. Here the two marked stones are cutting points. Black 1 is atari, White answers at 2, Black 3 kills. Bill: Black could play 3 first.
- **Why checkable:** Play Black 1, White 2, Black 3. After Black 3 the White group has three liberties.
- **Notes:** The kill is the remaining three-point shape. Immediate capture is not claimed.

### Nakade example 2: a cutting point lets White kill a bent four

- **Page:** [NakadeExample2](https://senseis.xmp.net/?NakadeExample2) and `/Discussion`
- **Claim:** White 1 or `a` kills this seemingly alive bent four. Another nakade enabled by a cutting point, often linked with shortage of liberties. Discussion: Bill is unsure this is nakade in the technical sense. John F. follows Hayashi: the base meaning is a move inside a continuous surrounding group; X-moku nakade is a counter phrase, not a shape name. Chinese dian is the related term.
- **Why checkable:** Read the White 1 or `a` sentence and the discussion’s technical-sense doubt.
- **Notes:** Life-and-death claim. No immediate capture on the dump diagram.

### Nakade example 3: four-moku and two-moku differ by three liberties

- **Page:** [NakadeExample3](https://senseis.xmp.net/?NakadeExample3)
- **Claim:** Intermediate. Go Seigen–Fujisawa, Modern Famous Games vol. 6 p. 59. Both players thought Black should take the two marked stones. That is a mistake: White wins the semeai. Commentary: the corner is four moku nakade, so White has five liberties. Bill: after Black’s atari and White’s capture of four, the shape is four moku nakade. Correct play fills first, then takes. Black’s later beautiful play threatens a one-move approach ko. White’s corner becomes two moku nakade rather than four moku nakade, a difference of three liberties. Bill later: moku counting refers to the eye size when the next nakade is played.
- **Why checkable:** Play Black’s mistaken capture of the two marked White stones. Read the three-liberty difference sentence.
- **Notes:** The remainder test plays the two-stone capture.

### Squeeze tesuji forces dumpling shape and can capture

- **Page:** [SqueezeTesuji](https://senseis.xmp.net/?SqueezeTesuji); aliases `Squeeze`, `Shibori`, `Squeezing`, `Wringer`
- **Claim:** Chinese 滚包 / 滚打. Japanese シボリ. Korean 조여 붙이다. A squeeze forces the opponent into inefficient dumpling shape, often after a sacrifice. It wrings liberties by atari or atari threats. Example 1: Black invites the cut, sacrifices, forces, and squeezes, leaving White in dango. Example 2: lethal squeeze; White 4 connects; Black kills. Example 3: White seals Black in and Black is dead. Top two examples from goproblems.com. `Squeeze` is an alias.
- **Why checkable:** Confirm the alias. Play the lethal line through White’s connect and Black 5. The connected White group of six has one liberty.
- **Notes:** The remainder test plays that atari. The kill is the remaining liberty.

### Squeeze discussion rejects the light-treatment diagram as aji-keshi

- **Page:** [SqueezeTesuji/Discussion](https://senseis.xmp.net/?SqueezeTesuji/Discussion)
- **Claim:** aLegendWai suggests White can treat the stones lightly and sacrifice for a few points. crux: the diagram is an unmitigated disaster; overconcentrated shape is not the issue; at best it is aji-keshi. Charles: it is bad play; forcing play is not necessarily good.
- **Why checkable:** Read the disaster sentence and the aji-keshi sentence.
- **Notes:** Evaluation commentary.

### Squeeze in joseki: Black need not defend the cut if the net and squeeze work

- **Page:** [SqueezeTesujiInJoseki](https://senseis.xmp.net/?SqueezeTesujiInJoseki)
- **Claim:** First reaction: defend the cut at `a` only if the ladder favours White. That analysis is incorrect. If White cuts, Black ataris and nets. White’s break-free attempt is met by a squeeze tesuji. After the capture and the next atari, the cut failed. The start is a common san-san invasion under Black’s hoshi. Marked White stones or a liberty fill prevent the squeeze. An alternative capture does not use squeeze; one reply threatens snapback.
- **Why checkable:** Read the incorrect-analysis sentence and the snapback sentence.
- **Notes:** Joseki reading. Action 1 and Action 2 are game illustrations: Action 1 sacrifices two Black stones and nets White’s cutting stones; Action 2 White resigned after the squeeze.

### Net / geta captures by blocking exits; Geta and Nets are aliases

- **Page:** [Net](https://senseis.xmp.net/?Net); aliases [Geta](https://senseis.xmp.net/?Geta), [Nets](https://senseis.xmp.net/?Nets)
- **Claim:** Introductory path. Chinese 枷 / 枷吃. Japanese 下駄 / ゲタ. Korean 장문. A net captures one or a few stones by blocking the exits. Basic form: if Black `a`, White `b`; if Black `c`, White `d`. A more complicated net is also printed. Potential nets guard connections; see Net example 9. `Geta` and `Nets` are aliases. Net example 1: the marked play is canonical; either `a` also captures, a knight’s move net. Net example 2 is a diagram titled Geta. Geta etymology: the Japanese word means sandals or clogs; Kageyama gives the same private etymology.
- **Why checkable:** Confirm both aliases. After White’s net, play Black `a` and White `b`, and Black `c` and White `d`.
- **Notes:** The remainder test plays both answers. Net example 9: Black has three nets; choice 2 looks like a ladder but is not.

### Nets are better than ladders is an alias of Net versus ladder

- **Page:** [NetVersusLadder](https://senseis.xmp.net/?NetVersusLadder); alias [NetsAreBetterThanLadders](https://senseis.xmp.net/?NetsAreBetterThanLadders)
- **Claim:** Andre Engels: a net is generally better because it does not risk a ladder block. Morten Pahle: a ladder is quicker when the capture keeps a group alive; a net can cost a liberty. Taisha: the books’ ladder condition is not replaced by the net continuation, because the marked Black stone remains. Kageyama: when two captures work, choose the firmer. Dieter: ladders have long-range aji; nets have short-range aji. A short ladder is often preferred to a net.
- **Why checkable:** Confirm the alias. Read the ladder-block sentence and the long-range / short-range sentence.
- **Notes:** Proverb commentary.

### Ladder reduces two liberties to one at each step; Ladders is an alias

- **Page:** [Ladder](https://senseis.xmp.net/?Ladder); alias [Ladders](https://senseis.xmp.net/?Ladders)
- **Claim:** Introductory. Chinese 征子 / 征. Japanese シチョウ. Korean 축. A ladder captures by reducing the defender from two liberties to one at each step. If White tries to escape, Black ataris until capture. A long ladder can cross the board. A stone in the path breaks the ladder; after the break Black is in atari and the formation is full of double-atari cuts. Proverb: if you don’t know ladders, don’t play go. Any series of ataris forcing stones around is a ladder, including straight and bent ladders. Crasmaru and Tromp: computing ladders is PSPACE-complete on arbitrarily large boards. `Ladders` is an alias.
- **Why checkable:** Play the nine-move dump ladder. The White group then has one liberty; Black’s capture removes five White stones. Confirm the alias.
- **Notes:** The remainder test plays that capture.

### Ladder breaker: the marked stone puts Black in atari

- **Page:** [Ladder](https://senseis.xmp.net/?Ladder) broken-ladder diagrams; SGFs `598f5ffbeb283b3df0c07d45107be104`, `660e621c12ee706ed25d76d1bccb07ac`
- **Claim:** With the marked White stone in the path, after the continuation Black is suddenly in atari and cannot continue. White can capture a stone. Black’s formation has cutting points that are double ataris. Disaster for Black.
- **Why checkable:** Play the dump continuation. A Black stone is then in atari.
- **Notes:** Played on the 19×19 dump SGF. No extra rule.

### Ladder exercises: index, basic exercise fails with three liberties, exercise 2 is connect-and-die

- **Page:** [LadderExercises](https://senseis.xmp.net/?LadderExercises); `BasicLadderExercise1`; `LadderExercise1`–`6`
- **Claim:** Index lists Basic Ladder Exercise 1, Ladder Exercises 1–6, Longest Ladder Problem, Valentine’s Day Problem, Nakayama Ladder Problem, and Hayashi Gembi’s Loose Ladder. Basic exercise solution: White gets 3 liberties and can double-atari; the star-point projection shows the ladder fails. Exercise 1: Weon–Chang Hao; if Black does not give up the corner, White’s exchange makes the ladder work. Exercise 2: 2000 Honinbo Cho–O; after the ladder White resigned; if White captures a stone, Black captures the whole group in connect-and-die; O won the match 4–2. Exercise 3: the intended ladder breaker is ineffective; the ladder changes direction halfway. Exercise 4: Black can capture a stone. Exercise 5: Feng–Jiang 2004; both missed the ladder; Feng later won. Exercise 6 is the reading-techniques diagram; the solution is diagram-only. Exercise 4b asks how White should continue given that the ladder works. Exercise 1 Attempts: unkx80 plays the exchange and says the ladder then works; ChrisSchack notes the first-diagram move threatens the corner. Exercise 4b Attempts: White continued with an attack on the top-left group; the dump links the KGS game record.
- **Why checkable:** Read the 3-liberties sentence, the connect-and-die sentence, and the 4–2 match result.
- **Notes:** Whole-board exercises. The remainder tests use the textbook Ladder diagram rather than the 19×19 game records.

### Ladder reading techniques: Kageyama says read move by move; shortcuts are disputed

- **Page:** [Ladder/ReadingTechniques](https://senseis.xmp.net/?Ladder/ReadingTechniques) and `/Example`
- **Claim:** Kageyama: ladders teach patient reading, black white black white; no triangle theorem. Workaround 1 marks six diagonal breaker lines, with exceptions `a`, `b`, `c`. Workaround 2 reads only the zigzag until a possible breaker. Workaround 3 treats hoshi stones as equivalent to shorten the read. Klaus and Kageyama reject shortcuts. Ladder Exercise 6 is the “does the ladder work?” diagram. `/Example`: Malweth says White cannot escape and Black has a squeeze tesuji; other variations remain disputed on the dump page.
- **Why checkable:** Read Kageyama’s no-shortcut sentence and the six-diagonal-lines sentence.
- **Notes:** Reading advice. `/Example` is not a settled capture count.

### Kyu exercise 107 ends in damezumari; connecting at `a` loses the whole group

- **Page:** [KyuExercise107](https://senseis.xmp.net/?KyuExercise107) and `/Solution`
- **Claim:** Listed by ShortageOfLibertiesExercises. Black to play. Dieter: many variations to be added. Solution starts with cutting and ends in damezumari. The marked stones cannot live alone. The sequence places the White stones in atari. They cannot be saved by connecting at `a`, because that group has only two liberties `a` and `b`. The connection fills one liberty and Black takes the whole group at `b`.
- **Why checkable:** Read the two-liberties sentence and the whole-group capture sentence.
- **Notes:** Shortage remainder from Batch 22. Solution diagram is a long edge crop; the finding records the printed liberty count.

### Remaining unread pages after Batch 23

This batch folded the named Batch 22 remainder: capture three to make an eye, triple ko, eternal life, the KoFighting path, nakade examples 1–3, squeeze tesuji, net / geta, and the ladder exercise index plus exercises 1–6. Still thin or missing: Snapback Problem 0/23/33 solutions; DoubleSnapback Solution1–3; Problem 41 Attempts; Net Examples 3–8 and 10–12; composed ladder problems LongestLadderProblem, NakayamaLadderProblem, and Hayashi Gembi’s Loose Ladder. LadderExercise4b has Attempts only; the dump has no Solution page. Humour pages were not in this batch.

## High-value pages still not fully folded after Batch 23

Batch 23 read the named thin pages from Batch 22. Still available: remaining Net examples, composed ladder problems, and the dump-missing snapback solution pages.

## Batch 23 sweep stats

- Round check: `NEXT_TASKS.md` still Round 6; no Round 7 / `NEW_ASSIGNMENT`
- HTML pages fully read: CaptureThreeToMakeAnEye and aliases CaptureThreeToGetAnEye / CapturesThreeToMakeAnEye; TripleKo and Discussion; EternalLife; EternalKo; KoFighting; BasicsOnKos; BasicKoFightExample; KoThreatEvaluation; KoPreparation; AnExampleOfRemovingALocalThreat; NakadeExample1; NakadeExample2 and Discussion; NakadeExample3; SqueezeTesuji and Discussion; Squeeze; SqueezeTesujiInAction1; SqueezeTesujiInAction2; SqueezeTesujiInJoseki; Net and aliases Geta / Nets; NetExample1; NetExample2; NetExample9; NetVersusLadder; NetsAreBetterThanLadders; GetaEtymology; Ladder and alias Ladders; Ladder/Example; Ladder/ReadingTechniques; LadderExercises; BasicLadderExercise1 and Solution; LadderExercise1–6 and surviving Solution pages; LadderExercise1/Attempts; LadderExercise4b and Attempts; LadderAndNet; KyuExercise107 and Solution
- Batches 1–22 prefix sha256 before this append: `9c70eb569c9b94e8b693d1de088bb5c6170e5c4f1aab0302437a363eab3d19b2`
- New checkable findings this batch: 28
