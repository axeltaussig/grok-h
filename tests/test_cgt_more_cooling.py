"""Extra Nakamura cooling cases, including switches that stay unsimplified.

`{4 | 0}` cooled by 2 is 2, matching the existing suite. Larger odd and
even switches such as `{5 | 0}` and `{6 | 0}` currently remain switches
after cooling by 2. These tests record that current behaviour.
"""

from fractions import Fraction

from exact_math.cgt import cool, cool_by_two, game


def test_cooling_a_number_leaves_the_number():
    assert cool(3, 2) == 3
    assert cool_by_two(Fraction(1, 2)) == Fraction(1, 2)


def test_cool_by_two_on_small_integer_switches():
    assert cool_by_two(game([1], [0])) == 0
    assert cool_by_two(game([2], [0])) == 1
    assert cool_by_two(game([3], [0])) == Fraction(3, 2)
    assert cool_by_two(game([4], [0])) == 2
    assert cool_by_two(game([4], [1])) == Fraction(5, 2)
    assert cool_by_two(game([6], [2])) == 4


def test_cool_by_two_leaves_some_larger_switches_unsimplified():
    five = cool_by_two(game([5], [0]))
    six = cool_by_two(game([6], [0]))
    eight = cool_by_two(game([8], [0]))
    neg = cool_by_two(game([0], [-6]))
    assert str(five) == "{Num(3) | Num(2)}"
    assert str(six) == "{Num(4) | Num(2)}"
    assert str(eight) == "{Num(6) | Num(2)}"
    assert str(neg) == "{Num(-2) | Num(-4)}"


def test_cooling_four_zero_by_one_does_not_match_capturing_race_cooling():
    assert str(cool(game([4], [0]), 1)) == "{Num(3) | Num(1)}"
    assert cool_by_two(game([4], [0])) == 2
