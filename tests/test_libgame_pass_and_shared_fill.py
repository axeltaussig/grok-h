"""Liberty-game pass, exclusive fill, and last-shared capture.

These sit under the SL no-eye trust gate. Two passes end as seki.
Filling the last shared liberty captures even when the mover also
hits zero liberties. Filling a last exclusive liberty without a
shared capture is suicide and illegal.
"""

from exact_math.board import BLACK, WHITE
from exact_math.libgame import (
    LibState,
    Outcome,
    apply_fill_exclusive,
    apply_fill_shared,
    apply_pass,
    evaluate_state,
    legal_actions,
    terminal_outcome,
)


def test_two_passes_are_seki():
    state = LibState(black_excl=1, white_excl=1, shared=0, to_move=BLACK)
    after = apply_pass(apply_pass(state))
    assert after.passes == 2
    assert terminal_outcome(after) == Outcome.SEKI


def test_one_pass_is_not_terminal():
    state = LibState(black_excl=1, white_excl=1, shared=0, to_move=BLACK)
    after = apply_pass(state)
    assert after.passes == 1
    assert terminal_outcome(after) is None
    assert after.to_move == WHITE


def test_fill_last_exclusive_liberty_captures():
    state = LibState(black_excl=1, white_excl=1, shared=0, to_move=BLACK)
    after = apply_fill_exclusive(state, WHITE)
    assert after is not None
    assert after.captured == WHITE
    assert terminal_outcome(after) == Outcome.BLACK_WIN


def test_self_fill_of_last_exclusive_without_capture_is_illegal():
    state = LibState(black_excl=1, white_excl=2, shared=0, to_move=BLACK)
    assert apply_fill_exclusive(state, BLACK) is None


def test_last_shared_fill_captures_when_both_counts_hit_zero():
    state = LibState(black_excl=0, white_excl=0, shared=1, to_move=WHITE)
    after = apply_fill_shared(state)
    assert after is not None
    assert after.captured == BLACK
    assert terminal_outcome(after) == Outcome.WHITE_WIN


def test_two_shared_zero_exclusive_is_seki_for_either_first_player():
    black_first = LibState(black_excl=0, white_excl=0, shared=2, to_move=BLACK)
    white_first = LibState(black_excl=0, white_excl=0, shared=2, to_move=WHITE)
    assert evaluate_state(black_first) == Outcome.SEKI
    assert evaluate_state(white_first) == Outcome.SEKI


def test_legal_actions_include_pass_and_shared_fill():
    state = LibState(black_excl=1, white_excl=1, shared=1, to_move=BLACK)
    names = {name for name, _nxt in legal_actions(state)}
    assert "pass" in names
    assert "fill_shared" in names
    assert "fill_opponent_exclusive" in names
