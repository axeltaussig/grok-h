"""Documented eye-shape variants missing from test_eyes.py.

Rectangular six 0/1/≥2 OL already exist. These cases cover the rest of
the SL tables: dead one- and two-point eyes, living five-point shapes,
twisted four, OL≥3 / other-corner embeddings, and twisted four in the
corner (same logic as bent four in the corner).
"""

from exact_math.eyes import classify_points, infer_location


RECT_SIX = ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1))
RECT_EIGHT = tuple((r, c) for r in range(4) for c in range(2))
SQUARE_NINE = tuple((r, c) for r in range(3) for c in range(3))
TWISTED_FOUR = ((0, 0), (0, 1), (1, 1), (1, 2))
BENT_FOUR_CORNER = ((0, 0), (1, 0), (2, 0), (2, 1))


def test_one_point_and_two_point_eyes_are_dead_as_they_stand():
    one = classify_points([(3, 3)])
    two = classify_points([(3, 3), (3, 4)])
    bent_two = classify_points([(3, 3), (4, 3)])
    assert one.name == "one-point eye"
    assert one.status == "dead"
    assert one.stones_to_kill == 0
    assert one.effective_liberties == 1
    assert two.name == "two-point eye"
    assert two.status == "dead"
    assert two.stones_to_kill == 0
    assert bent_two.status == "dead"
    assert bent_two.effective_liberties == 2


def test_living_five_point_shapes_are_alive_with_eight_liberties():
    shapes = {
        "T-five": [(0, 0), (0, 1), (0, 2), (1, 1), (2, 1)],
        "Z-five": [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)],
        "V-five": [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
        "stick-plus-five": [(0, 0), (0, 1), (0, 2), (0, 3), (1, 1)],
    }
    for name, pts in shapes.items():
        classified = classify_points(pts)
        assert classified.name == name
        assert classified.status == "alive"
        assert classified.stones_to_kill == 2
        assert classified.effective_liberties == 8


def test_twisted_four_in_the_centre_is_alive():
    classified = classify_points(TWISTED_FOUR)
    assert classified.name == "twisted four"
    assert classified.status == "alive"
    assert classified.stones_to_kill == 2
    assert classified.effective_liberties == 5


def test_rectangular_six_in_the_corner_three_outside_liberties_is_alive():
    classified = classify_points(
        RECT_SIX, location="corner", outside_liberties=3
    )
    assert classified.status == "alive"
    assert classified.local_result == "alive"
    assert classified.stones_to_kill == 2


def test_rectangular_six_other_corner_embedding_still_keys_off_outside_liberties():
    lower_right = ((16, 17), (16, 18), (17, 17), (17, 18), (18, 17), (18, 18))
    rotated = ((0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1))
    assert infer_location(lower_right, 19) == "corner"
    dead = classify_points(rotated, location="corner", outside_liberties=0)
    ko = classify_points(lower_right, location="corner", outside_liberties=1)
    assert dead.name == "rectangular six"
    assert dead.status == "dead"
    assert ko.status == "unsettled"
    assert ko.local_result == "ko"


def test_rectangular_eight_two_outside_liberties_stays_alive_with_seven_points():
    classified = classify_points(
        RECT_EIGHT, location="corner", outside_liberties=2
    )
    assert classified.status == "alive"
    assert classified.local_result == "alive with 7 points"


def test_rectangular_eight_on_the_side_keeps_centre_alive_status():
    classified = classify_points(RECT_EIGHT, location="edge")
    assert classified.status == "alive"
    assert classified.name == "rectangular eight"


def test_square_nine_in_the_corner_without_ol_argument_uses_zero_ol_line():
    classified = classify_points(SQUARE_NINE, location="corner")
    assert classified.status == "unsettled"
    assert classified.local_result == "sente seki; tenuki dies to bulky five"


def test_square_four_on_the_side_stays_dead_with_five_liberties():
    classified = classify_points([(0, 0), (0, 1), (1, 0), (1, 1)], location="edge")
    assert classified.status == "dead"
    assert classified.effective_liberties == 5


def test_bent_four_in_the_corner_zero_outside_liberties_is_ko():
    classified = classify_points(
        BENT_FOUR_CORNER, location="corner", outside_liberties=0
    )
    assert classified.status == "unsettled"
    assert classified.local_result == "ko"


def test_infer_location_detects_the_other_three_corners():
    assert infer_location([(0, 18), (0, 17), (1, 18)], 19) == "corner"
    assert infer_location([(18, 0), (18, 1), (17, 0)], 19) == "corner"
    assert infer_location([(18, 18), (18, 17), (17, 18)], 19) == "corner"
    assert infer_location([(0, 5), (0, 6), (1, 5)], 19) == "edge"
    assert infer_location([(9, 9), (9, 10), (10, 9)], 19) == "center"


def test_twisted_four_in_the_corner_follows_bent_four_outside_liberty_split():
    # SL TwistedFourInTheCorner: same logic as bent four in the corner.
    # Fewer than two outside liberties → ko; ≥2 → alive.
    zero = classify_points(TWISTED_FOUR, location="corner", outside_liberties=0)
    one = classify_points(TWISTED_FOUR, location="corner", outside_liberties=1)
    two = classify_points(TWISTED_FOUR, location="corner", outside_liberties=2)
    bent_zero = classify_points(
        BENT_FOUR_CORNER, location="corner", outside_liberties=0
    )
    bent_two = classify_points(
        BENT_FOUR_CORNER, location="corner", outside_liberties=2
    )
    assert bent_zero.local_result == "ko"
    assert bent_two.status == "alive"
    assert zero.status == "unsettled"
    assert zero.local_result == "ko"
    assert one.status == "unsettled"
    assert one.local_result == "ko"
    assert two.status == "alive"
