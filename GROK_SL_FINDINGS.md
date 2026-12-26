# Sensei's Library deep-mine: checkable formal structure

**Date:** 2026-12-26  
**Branch:** `grok-honinbo`  
**Purpose:** Candidate claims for folding into the exact-math concept map. Not a concept-map edit.

## Method

- Corpus: CHM extract at `/tmp/senseis_extracted/pages/` — **18,987 HTML pages**.
- Filename index of all stems; name-family filter (~350 high-value pages extracted to text via BeautifulSoup).
- Content `rg` across the full HTML tree for: formula, theorem, if and only if, lemma, proof, necessary and sufficient, seki is (not) possible, fighting/approach liberty, fill outside, eyes win, four is five, meari, Benson, nakade libert, biggest known, exclusive libert, unconditional life, pass-fight, always/never dead/alive, eyespace value, library of eyes, corridor, cooling by 2, half-eye, antiseki, two-headed dragon, moonshine, thousand-year ko, semeai mnemonic, desirability, status abbreviation, race to capture, Hunter, Müller, Landman, Jasiek, and related L&D/semeai terms.
- Pages **read in full** (not just grep hits): capturing-race family, eye-liberty family, Benson/pass-alive/topological life, nakade/killing-shapes/notchers, rectangular-six/eight / square-nine / bent-four / comb, seki taxonomy (enclosing/cutting/cubic/anti/false-eye/bulky-five/one-stone), ko anomalies (moonshine, 10k-year, double ko, superko, 1-eye-flaw), CGT eye/semeai pages, approach-move / fighting-liberty / exclusive/inside liberties, farmer's-hat half-eye, two-hanes, eyes-that-lose-liberties, fill-outside-first, four-die-six-live, smallest two-eye groups, biggest nakade, desirability hierarchy, L&D abbreviations, counting points in seki, Hunter book page, almost-fill, unsettled-three, instant eye tester, formal definitions of eye, Japanese L&D, territory/area proof, double shortage, sending-three-returning-two.
- This file is updated in batches on `grok-honinbo`. Batch 1: 36 findings. Batch 2 adds Hunter types, almost-fill, corner 8/9, scoring theorem, static eye-tester, status iff, double damezumari.

## Summary counts

| Group | Count |
| --- | ---: |
| Already in exact-math work (do not treat as new) | 7 |
| Formulas | 9 |
| Taxonomies / tables | 13 |
| Implications / impossibilities | 21 |
| Other formal structure | 8 |
| **New checkable findings** | **51** |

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

## High-value pages indexed but not fully folded yet

Still thin (titles only): `RaceToCaptureInTheCorner` (sekitou shibori / Hunter type 3 in the corner), `EntropyOfCapturingValue` (heuristic ln n! liberty entropy; not a theorem), `NinePointEyePossibleSeki` / `TenPointEyePossibleSeki`, `BulkyFiveWeirdCases` (non-vital-point lives that leave threats), `BulkyEightInTheCorner`, `WalkieTalkieSeven`, `SendingThreeReturningTwo` (cycle of 5; ruleset split), `IngSpightKoRule`, `LongCycleRule`, `WMSSDameSekiChallenge`, `Oiotoshi`, `UnderTheStones`, remaining notcher classes, `BasicLivingEyeShapes`, `DeadEyeShapes`, `SekiCollapse`, `FoolsSeki`, `CubicSeki` generator `(12+2i)²` board with `3+3i` liberties each, `MiaiValuesList`, `CorridorInfinitesimals`, `Chilling`.

## Sweep stats (for reproducibility)

- Pages in extract: 18,987
- HTML files matching `formula`: 183; `theorem`: 28; `if and only if|iff`: 58; `Benson`: 22; `jasiek`: 237; `nakade`: 158; `bent four in the corner`: 99; `unconditional`: 250; `superko`: 234; `half-eye`: 33; `seki is (not) possible`: 5
- Text extracts this worker wrote under `/tmp/sl_mine/text/`: 348 pages
)
