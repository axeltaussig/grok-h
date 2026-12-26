from exact_math.cgt import cool_by_two, game, outcome_vs_zero


def test_nakamura_cooling_by_two_on_four_zero_switch():
    # Nakamura: {4 | 0} cooled by 2 yields 2.
    cooled = cool_by_two(game([4], [0]))
    assert cooled == 2


def test_cooling_by_one_is_not_the_capturing_race_operator():
    from exact_math.cgt import cool

    cooled_by_one = cool(game([4], [0]), 1)
    cooled_by_two = cool_by_two(game([4], [0]))
    assert cooled_by_two == 2
    assert cooled_by_one != cooled_by_two


def test_positive_cooled_value_favours_black():
    assert outcome_vs_zero(2) == "black"
    assert outcome_vs_zero(-1) == "white"
    assert outcome_vs_zero(0) == "second"
