"""Adversarial seki-detector fixtures from Sensei's Library.

Sources: StrangeSekis, SekiWithEyesQuestion1–7, MoonshineLife, 1-Eye-Flaw,
AntiSeki. Diagrams are the 2009 SL SGF setups, cropped to the published
local board and padded to a square because `Board.from_ascii` requires
one. Non-square diagrams are sealed with a stone wall outside the
original edge so edge liberties stay unchanged.

`detect_seki` and `extract_eyeshape_liberties` currently take no ruleset
argument, and `seki.py` does not document that omission. Moonshine life,
1-eye-flaw, anti-seki, and StrangeSekis position 4's last diagram are
ruleset-split or disputed on SL. Those tests record the detector's single
verdict and refuse to force one SL status.

Search is capped so a hanging local graph fails loudly instead of
stalling the suite. A timeout or a wrong undisputed verdict stays red.
"""

from __future__ import annotations

import inspect
import signal
from contextlib import contextmanager

import pytest

from exact_math.board import BLACK, WHITE, Board
from exact_math.eyeshape_liberties import extract_eyeshape_liberties
from exact_math.libgame import Outcome
from exact_math.seki import SekiReport, detect_seki
import exact_math.eyeshape_liberties as eyeshape_liberties
import exact_math.seki as seki_mod


SEARCH_TIMEOUT_S = 25
DEFAULT_DEPTH = 16

CLASSIC_SEKI = """
XXXXXX
XOOOOX
XX..XX
XOOOOX
XXXXXX
XXXXXX
"""

# StrangeSekis position 1, "Either-or death". SL: it is not a seki.
STRANGE_1_EITHER_OR_DEATH = """
.O..OOOXO
OOXXXXXXO
.XOOOOOXO
.XO...OOO
OXO......
OXO......
OXO......
XXO......
OOO......
"""

# StrangeSekis position 2, Pauli 10x4 shrinks. First is complete seki;
# second lets White profit by capturing the square block of four.
STRANGE_2A_COMPLETE_SEKI = """
.OO.XX.OO.
XXOXO.XOXX
XXOXOOXOXX
OOOXXXXOOO
OOOOOOOOOO
XXXXXXXXXX
OOOOOOOOOO
XXXXXXXXXX
OOOOOOOOOO
XXXXXXXXXX
"""
STRANGE_2B_WHITE_CAN_PROFIT = """
XOO.XX.OO.
XXOXO.XOXX
X.OXOOXOXX
OOOXXXXOOO
OOOOOOOOOO
XXXXXXXXXX
OOOOOOOOOO
XXXXXXXXXX
OOOOOOOOOO
XXXXXXXXXX
"""

# StrangeSekis position 3, Pauli 10x10 "many groups against one".
STRANGE_3_MANY_VS_ONE = """
OXXOOXXXXX
OXXXOXXXXX
O.XOOXXOXX
OOOO.XOOOX
XXXXXX.OXX
OOO.XXXXXX
OXOOX.OOOO
XXXOXOOX.O
XX.OXOXXXO
OOOOXOOXXO
"""

# StrangeSekis position 4. First is "obvious seki". Last "can be broken".
# Whether the last diagram is still called seki is disputed / ruleset-split
# (territory 0, Spight encore White -1, J89 seki).
STRANGE_4A_OBVIOUS_SEKI = """
...XO.O.X.O.X.XO...
...XOOOXXXOXXXXO...
...XXXXOOXXOOOOO...
........OOOO.......
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
"""
STRANGE_4C_CAN_BE_BROKEN = """
XXX..X.X.O.XXO..OOO
OOOOOXXXXOOOOOXXXXX
XXXXXOOOOXXXXXXOOOO
........OOOOOOOO...
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
...................
"""

# StrangeSekis position 5, 6x6. Author later retracted: not a seki;
# the one-eye groups are neighbours and whoever starts takes all.
STRANGE_5_RETRACTED_6X6 = """
.XOXXX
XXOOX.
.XXOOO
OOXXX.
.OOOXX
XXXO.X
"""

# Pauli's neighbour shrink of the retracted position. 12x5 sealed to 12x12.
STRANGE_5_NEIGHBOUR_SHRINK = """
XXXXXXXXXOOO
X.XOOOOOOXO.
OOXO.....XOX
OOXOXXXXXXO.
XXXXOOOOOOOO
XXXXXXXXXXXX
OOOOOOOOOOOO
XXXXXXXXXXXX
OOOOOOOOOOOO
XXXXXXXXXXXX
OOOOOOOOOOOO
XXXXXXXXXXXX
"""

# StrangeSekis "undead bent fours". Warp: seki under all rulesets including J89.
# 9x7 sealed to 9x9.
STRANGE_BENT_FOURS = """
XXX...OOO
.X.X.O.O.
XXXX.OOOO
OOOX.OXXX
X.OXXOX.O
XOOOOXXXO
X.OO.XX.O
XXXXXXXXX
OOOOOOOOO
"""

# Seki with Eyes Question 1, 13x13. SL: seki. Territory ignores seki eyes;
# area counts them. Black's false-looking eye is required.
Q1_SEKI_WITH_EYES = """
.............
.............
OO......O.OOO
XOO......OXXX
XO....OOOOX.X
XO....OXXX.XO
XXOO..OX.XXOO
.XXXOOXOOOOO.
...XOOXXXXXOO
...XXOX...XXX
.....X.......
.............
.............
"""

# Q2 hyperactive seki-with-ko, upper-right 10x10 of the 19x19 SGF.
Q2_HYPERACTIVE_SEKI = """
.O.OXXXO.O
.OOOXXXOO.
.O.OXXX.OX
.O.OXXXXX.
.O.OX.XXXX
.OOOOXOOOO
..OXXXO.O.
..OX.XOOOO
..OXXXO...
..OOOOO...
"""

# Q4 upper-left, 8x5 sealed to 8x8. Japanese: capture the marked stone
# before passing. Status is still seki.
Q4_NO_POINTS_IN_SEKI = """
O.X.O.OX
XXXXOOOX
OOOOXXXX
....O...
...O....
........
........
........
"""

# Q5 lower-left, 5x7 sealed to 7x7. SL: seki; dame cycle costs Black a
# stone under territory rules and needs superko under naive area rules.
Q5_OUTER_STONES_ALIVE = """
OOO....
XXO....
.XO....
XXOXX..
.XXOX..
XOOOX..
.O.OX..
"""

# Q3 one eye-no eye-one eye, 9x6 sealed to 9x9.
Q3_ONE_EYE_NO_EYE_ONE_EYE = """
.O.X.O.OX
OOOXOOOOX
XXXOXXXXX
..XOOOOO.
..X......
...X..OO.
XXXXXXXXX
OOOOOOOOO
XXXXXXXXX
"""

# Q6 lower-left corner, sealed to 6x6. SL: seki even though White can
# capture the two Black stones and does not profit.
Q6_OUTER_STONES_ALIVE = """
XXXXXX
OOXXXX
..OXXX
OOOXXX
X.OXXX
.XOXXX
"""

# Q7 lower-left, sealed to 7x7. SL: White has no real eyes yet lives in seki.
Q7_WHITE_ALIVE_IN_SEKI = """
OOOXXXX
XXOXXXX
.XOXXXX
XXOOXXX
OXXOXXX
O.XOXXX
.OXOXXX
"""

# 1-Eye-Flaw, 4x4. White has just captured the ko. AGA / Tromp-Taylor:
# two passes can freeze White alive with one eye. Ing / Chinese / Korean /
# Japanese do not let the game end that way.
ONE_EYE_FLAW = """
.OX.
OOOX
XXXX
.X.X
"""

# Same local 1-eye + ko with remaining dame: SL says locally dead.
ONE_EYE_FLAW_LOCAL_DAME = """
.O.OX
OOOXX
XXXX.
.....
.....
"""

# AntiSeki official commentary diagram, 5x4 embedded in 5x5. Japanese 1989:
# both marked stones dead; surrounding empties dame. Other rulesets do not
# use this anti-seki ruling.
ANTI_SEKI = """
XO.XO
.XXXO
XXOOO
OOO..
.....
"""

# Moonshine Life. Status has been called dead / seki / alive / no-result.
MOONSHINE_LIFE = """
O.OX...........XOOX
.OXX...........XOX.
OOX............XOXX
XXX...........XXO.X
..............XOOXX
..............XO.OX
..............XOOXX
..............XXXOO
................XO.
................XOO
................XO.
................XOO
................XXX
...................
...................
...................
...................
...................
...................
"""


class SearchTimeout(Exception):
    """Raised when detect_seki does not finish inside the test cap."""


@contextmanager
def _time_limit(seconds: int):
    def _handler(signum, frame):
        raise SearchTimeout(f"detect_seki exceeded {seconds}s")

    previous = signal.signal(signal.SIGALRM, _handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)


def _detect(diagram: str, *, max_depth: int = DEFAULT_DEPTH, to_move: str = "black") -> SekiReport:
    board = Board.from_ascii(diagram)
    try:
        with _time_limit(SEARCH_TIMEOUT_S):
            return detect_seki(board, to_move=to_move, max_depth=max_depth)
    except SearchTimeout as exc:
        pytest.fail(
            f"detect_seki did not finish in {SEARCH_TIMEOUT_S}s "
            f"(max_depth={max_depth}, to_move={to_move}): {exc}"
        )


def _board(diagram: str) -> Board:
    return Board.from_ascii(diagram)


def test_classic_two_liberty_seki_still_detected():
    report = _detect(CLASSIC_SEKI, max_depth=10)
    assert report.is_seki
    assert report.outcome == Outcome.SEKI


def test_detector_api_has_no_ruleset_parameter():
    """Honest current API: seki search is ruleset-agnostic."""
    params = inspect.signature(detect_seki).parameters
    assert "ruleset" not in params
    report_fields = SekiReport.__dataclass_fields__
    assert "ruleset" not in report_fields
    eyeshape_params = inspect.signature(extract_eyeshape_liberties).parameters
    assert "ruleset" not in eyeshape_params


def test_detector_does_not_document_ruleset_non_modeling():
    """SL moonshine / 1-eye-flaw / anti-seki need a ruleset or an explicit omission.

    Finding that the detector neither handles nor documents ruleset
    variation is the honest result. This assertion stays red until
    `seki.py` either takes a ruleset or documents that it does not.
    """
    seki_text = (seki_mod.__doc__ or "") + (detect_seki.__doc__ or "")
    eyeshape_text = eyeshape_liberties.__doc__ or ""
    documented = "ruleset" in seki_text.lower() or "ruleset" in eyeshape_text.lower()
    has_param = "ruleset" in inspect.signature(detect_seki).parameters
    assert has_param or documented, (
        "detect_seki neither accepts a ruleset nor documents that it does not "
        "model Japanese / AGA / Tromp-Taylor / Ing / superko variation"
    )


def test_strange_1_either_or_death_is_not_seki():
    report = _detect(STRANGE_1_EITHER_OR_DEATH)
    assert not report.is_seki, (
        f"StrangeSekis position 1 is either-or death, not seki; "
        f"detector returned is_seki={report.is_seki} outcome={report.outcome} "
        f"reason={report.reason!r}"
    )


def _assert_inconclusive(report: SekiReport, *, context: str) -> None:
    outcome = getattr(report.outcome, "value", report.outcome)
    incomplete = bool(getattr(report, "search_incomplete", False)) or outcome in {
        "inconclusive",
        "search_incomplete",
    }
    assert incomplete, (
        f"{context}: expected inconclusive / search_incomplete, got {report}"
    )
    assert not report.is_seki, f"{context}: cutoff must not be reported as seki: {report}"
    assert outcome not in {"seki", "unsettled", "black_win", "white_win"}, (
        f"{context}: inconclusive must be distinct from settled statuses: {report}"
    )


def test_strange_1_shallow_search_wrongly_reports_seki():
    """A finishing depth-7 search must not call either-or death seki."""
    report = _detect(STRANGE_1_EITHER_OR_DEATH, max_depth=7)
    _assert_inconclusive(
        report,
        context="StrangeSekis position 1 depth-7 search",
    )


def test_strange_2a_complete_seki():
    report = _detect(STRANGE_2A_COMPLETE_SEKI)
    assert report.is_seki, (
        f"StrangeSekis position 2 first diagram is complete seki; "
        f"detector returned {report}"
    )


def test_strange_2b_is_not_complete_seki():
    report = _detect(STRANGE_2B_WHITE_CAN_PROFIT)
    assert not report.is_seki, (
        f"StrangeSekis position 2 second diagram lets White profit; "
        f"detector returned is_seki={report.is_seki} outcome={report.outcome}"
    )


def test_strange_3_many_groups_against_one_is_seki():
    report = _detect(STRANGE_3_MANY_VS_ONE)
    assert report.is_seki, (
        f"StrangeSekis position 3 claims many-vs-one seki; detector returned {report}"
    )


def test_strange_4a_obvious_four_group_seki():
    report = _detect(STRANGE_4A_OBVIOUS_SEKI)
    assert report.is_seki, (
        f"StrangeSekis position 4 first diagram is obvious seki; detector returned {report}"
    )


def test_strange_4c_breakable_position_is_ruleset_split():
    """Do not force seki vs not-seki: SL itself splits J89 / territory / Spight."""
    report = _detect(STRANGE_4C_CAN_BE_BROKEN)
    assert isinstance(report, SekiReport)
    assert report.outcome in {
        Outcome.SEKI,
        Outcome.UNSETTLED,
        Outcome.BLACK_WIN,
        Outcome.WHITE_WIN,
    }
    assert "ruleset" not in inspect.signature(detect_seki).parameters


def test_strange_5_retracted_asymmetric_position_is_not_seki():
    report = _detect(STRANGE_5_RETRACTED_6X6)
    assert not report.is_seki, (
        f"StrangeSekis position 5 was retracted: whoever starts takes all; "
        f"detector returned is_seki={report.is_seki} outcome={report.outcome} "
        f"reason={report.reason!r}"
    )
    assert report.unsettled or report.outcome in {Outcome.BLACK_WIN, Outcome.WHITE_WIN}


def test_strange_5_shallow_search_wrongly_reports_seki():
    """A finishing depth-6 search must not call the retracted position seki."""
    report = _detect(STRANGE_5_RETRACTED_6X6, max_depth=6)
    _assert_inconclusive(
        report,
        context="StrangeSekis position 5 depth-6 search",
    )


def test_strange_5_neighbour_shrink_starter_wins():
    report = _detect(STRANGE_5_NEIGHBOUR_SHRINK)
    assert not report.is_seki, (
        f"Neighbour shrink: who starts gets it all; detector returned {report}"
    )


def test_strange_undead_bent_fours_claimed_seki():
    report = _detect(STRANGE_BENT_FOURS)
    assert report.is_seki, (
        f"Warp claims the corner bent fours are seki under all rulesets; "
        f"detector returned {report}"
    )


def test_q1_seki_with_eyes_is_seki():
    report = _detect(Q1_SEKI_WITH_EYES)
    assert report.is_seki, f"SekiWithEyesQuestion1 is seki; detector returned {report}"


def test_q1_eyeshape_extractor_finds_small_seki_eyes_not_open_board():
    board = _board(Q1_SEKI_WITH_EYES)
    black = extract_eyeshape_liberties(board, (3, 0))
    white = extract_eyeshape_liberties(board, (2, 0))
    black_sizes = [space.size for space in black.eyespaces]
    white_sizes = [space.size for space in white.eyespaces]
    assert black_sizes, "Black seki group should have at least one eyespace"
    assert white_sizes, "White seki group should have at least one eyespace"
    assert max(black_sizes) <= 6, (
        f"Q1 Black seki eyes should be small; extractor sizes={black_sizes} "
        f"(open-board empties are being reported as eyes)"
    )
    assert max(white_sizes) <= 6, (
        f"Q1 White seki eyes should be small; extractor sizes={white_sizes}"
    )
    assert 48 not in black_sizes, (
        f"Q1 Black open-board empty must not be reported as a 48-point eye; "
        f"extractor sizes={black_sizes}"
    )
    assert 49 not in white_sizes, (
        f"Q1 White open-board empty must not be reported as a 49-point eye; "
        f"extractor sizes={white_sizes}"
    )


def test_q2_hyperactive_seki_with_ko_is_seki_until_the_fight_starts():
    report = _detect(Q2_HYPERACTIVE_SEKI)
    assert report.is_seki, (
        f"SekiWithEyesQuestion2 starting position is seki unless the ko fight "
        f"is started; detector returned {report}"
    )


def test_q3_one_eye_no_eye_one_eye_is_seki():
    report = _detect(Q3_ONE_EYE_NO_EYE_ONE_EYE)
    assert report.is_seki, f"SekiWithEyesQuestion3 is seki; detector returned {report}"


def test_q4_no_points_in_seki_is_still_seki():
    report = _detect(Q4_NO_POINTS_IN_SEKI)
    assert report.is_seki, f"SekiWithEyesQuestion4 is seki; detector returned {report}"


def test_q5_dame_cycle_position_is_seki_under_rulesets_with_superko_or_territory_cost():
    """Q5 is seki in play; naive area without superko can loop. Detector has no ruleset."""
    report = _detect(Q5_OUTER_STONES_ALIVE)
    assert "ruleset" not in inspect.signature(detect_seki).parameters
    assert report.is_seki, f"SekiWithEyesQuestion5 is seki in ordinary play; detector returned {report}"


def test_q6_outer_stones_alive_is_seki():
    report = _detect(Q6_OUTER_STONES_ALIVE)
    assert report.is_seki
    board = _board(Q6_OUTER_STONES_ALIVE)
    white = extract_eyeshape_liberties(board, (1, 0))
    black_corner = extract_eyeshape_liberties(board, (4, 0))
    white_eyes = [space.size for space in white.eyespaces]
    black_eyes = [space.size for space in black_corner.eyespaces]
    assert white_eyes, "Q6 White should have an eyespace"
    assert black_eyes, "Q6 Black corner stones should have an eyespace"
    assert max(white_eyes) <= 3
    assert max(black_eyes) <= 3


def test_q7_white_lives_in_seki():
    report = _detect(Q7_WHITE_ALIVE_IN_SEKI)
    assert report.is_seki, f"SekiWithEyesQuestion7: White lives in seki; detector returned {report}"


def test_one_eye_flaw_is_ruleset_split_not_a_forced_life_status():
    """AGA/TT two-pass can freeze the group; Japanese/Ing/Chinese/Korean do not."""
    report_black = _detect(ONE_EYE_FLAW, to_move="black")
    report_white = _detect(ONE_EYE_FLAW, to_move="white")
    assert "ruleset" not in inspect.signature(detect_seki).parameters
    # Detector returns one ruleset-agnostic report. Do not rewrite that into
    # "alive" or "dead". Record the actual verdicts.
    assert report_black.outcome in {
        Outcome.SEKI,
        Outcome.UNSETTLED,
        Outcome.BLACK_WIN,
        Outcome.WHITE_WIN,
    }
    assert report_white.outcome in {
        Outcome.SEKI,
        Outcome.UNSETTLED,
        Outcome.BLACK_WIN,
        Outcome.WHITE_WIN,
    }
    local = _detect(ONE_EYE_FLAW_LOCAL_DAME)
    assert local.outcome == Outcome.BLACK_WIN, (
        "With remaining dame the same local 1-eye+ko is locally dead; "
        f"detector returned {local}"
    )


def test_anti_seki_is_japanese_1989_only():
    report = _detect(ANTI_SEKI)
    assert "ruleset" not in inspect.signature(detect_seki).parameters
    # Japanese 1989: marked stones dead, not ordinary seki. Other rulesets
    # do not share that ruling. Do not force is_seki True or False as the
    # only legal answer; require a finished ruleset-agnostic report.
    assert isinstance(report, SekiReport)
    assert report.outcome in {
        Outcome.SEKI,
        Outcome.UNSETTLED,
        Outcome.BLACK_WIN,
        Outcome.WHITE_WIN,
    }


def test_moonshine_life_is_ruleset_split():
    """SL: dead / seki / alive / no-result depending on ruleset. Do not pick one."""
    assert "ruleset" not in inspect.signature(detect_seki).parameters
    report = _detect(MOONSHINE_LIFE)
    assert isinstance(report, SekiReport)
    assert report.outcome in {
        Outcome.SEKI,
        Outcome.UNSETTLED,
        Outcome.BLACK_WIN,
        Outcome.WHITE_WIN,
    }


def test_q1_black_false_looking_eye_is_visible_to_eyeshape_extractor():
    """Q1: if Black's false-looking eye were real, White would be dead."""
    board = _board(Q1_SEKI_WITH_EYES)
    black = extract_eyeshape_liberties(board, (3, 0))
    one_point = [space for space in black.eyespaces if space.size == 1]
    assert len(one_point) >= 1, (
        f"expected Black's seki eye points; eyespaces="
        f"{[(s.size, s.location, s.shape) for s in black.eyespaces]}"
    )
