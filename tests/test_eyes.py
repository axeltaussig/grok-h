from exact_math.eyes import classify_points, infer_location


# Sensei's Library corner diagrams, mapped from SGF (a=0) to (row, col).
RECT_SIX_CORNER = ((0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (2, 1))
RECT_EIGHT_CORNER = tuple((r, c) for r in range(4) for c in range(2))
SQUARE_NINE_CORNER = tuple((r, c) for r in range(3) for c in range(3))
SQUARE_FOUR_CORNER = ((0, 0), (0, 1), (1, 0), (1, 1))
# BigEyesCanBeSmallInTheCorner: bulky five that shrinks (2 points on the first line).
BULKY_FIVE_CORNER_SHRINKS = ((0, 0), (0, 1), (1, 0), (1, 1), (1, 2))
# Same page: bulky five that stays a big eye (3 points on the first line).
BULKY_FIVE_CORNER_STAYS_BIG = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2))
# Same page: six-point corner eye (almost-filled rabbity six in the race
# diagram). Empty rabbity six is still unsettled; the race count is 6, not 11.
SIX_POINT_CORNER = ((0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1))
# A living six-point that is not rectangular six, used as a second liberty check.
LIVING_SIX_CORNER = ((0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 0))


def test_straight_and_bent_three_are_unsettled():
    straight = classify_points([(0, 0), (0, 1), (0, 2)])
    bent = classify_points([(2, 2), (2, 3), (3, 2)])
    assert straight.name == "straight three"
    assert straight.status == "unsettled"
    assert straight.stones_to_kill == 1
    assert straight.vital_points == ((0, 1),)
    assert bent.name == "bent three"
    assert bent.status == "unsettled"
    assert bent.vital_points == ((2, 2),)


def test_square_four_is_dead_pyramid_four_is_unsettled():
    square = classify_points([(0, 0), (0, 1), (1, 0), (1, 1)])
    pyramid = classify_points([(0, 0), (0, 1), (0, 2), (1, 1)])
    assert square.name == "square four"
    assert square.status == "dead"
    assert square.effective_liberties == 5
    assert pyramid.name == "pyramid four"
    assert pyramid.status == "unsettled"
    assert pyramid.vital_points == ((0, 1),)


def test_straight_four_and_bent_four_are_alive_in_the_centre():
    straight = classify_points([(0, 0), (0, 1), (0, 2), (0, 3)])
    bent = classify_points([(0, 0), (1, 0), (2, 0), (2, 1)])
    assert straight.status == "alive"
    assert bent.name == "bent four"
    assert bent.status == "alive"


def test_bent_four_in_the_corner_is_not_centre_alive():
    bent = classify_points([(0, 0), (1, 0), (2, 0), (2, 1)], location="corner")
    assert bent.status == "unsettled"
    assert bent.stones_to_kill == 1


def test_bulky_five_crossed_five_and_rabbity_six():
    bulky = classify_points([(0, 0), (0, 1), (1, 0), (1, 1), (1, 2)])
    crossed = classify_points([(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)])
    rabbit = classify_points([(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1)])
    assert bulky.name == "bulky five"
    assert bulky.status == "unsettled"
    assert bulky.effective_liberties == 8
    assert crossed.name == "crossed five"
    assert crossed.status == "unsettled"
    assert rabbit.name == "rabbity six"
    assert rabbit.status == "unsettled"
    assert rabbit.effective_liberties == 12


def test_eight_points_are_alive():
    pts = [(r, c) for r in range(2) for c in range(4)]
    classified = classify_points(pts)
    assert classified.size == 8
    assert classified.status == "alive"
    assert classified.name == "rectangular eight"


def test_rectangular_six_centre_and_side_are_alive():
    centre = classify_points(RECT_SIX_CORNER)
    side = classify_points(RECT_SIX_CORNER, location="edge")
    assert centre.name == "rectangular six"
    assert centre.status == "alive"
    assert centre.stones_to_kill == 2
    assert centre.effective_liberties == 12
    assert side.status == "alive"
    assert side.stones_to_kill == 2
    assert any("side keeps the centre status" in note for note in side.notes)


def test_rectangular_six_in_the_corner_zero_outside_liberties_is_dead():
    # SL RectangularSixInTheCorner diagram "No outside liberties":
    # attacker kills unconditionally at a; defender lives at a or b.
    classified = classify_points(
        RECT_SIX_CORNER, location="corner", outside_liberties=0
    )
    assert classified.name == "rectangular six"
    assert classified.status == "dead"
    assert classified.stones_to_kill == 0
    assert classified.vital_points == ((1, 1),)
    assert classified.local_result == "dead if attacker first"
    assert infer_location(RECT_SIX_CORNER, 19) == "corner"


def test_rectangular_six_in_the_corner_one_outside_liberty_is_ko():
    # SL diagram "One outside liberty": best attacker result is rogue ko.
    # White's failure: killing placement does not put the defender in atari.
    classified = classify_points(
        RECT_SIX_CORNER, location="corner", outside_liberties=1
    )
    assert classified.status == "unsettled"
    assert classified.stones_to_kill == 1
    assert classified.vital_points == ((1, 1),)
    assert classified.local_result == "ko"
    joined = " ".join(classified.notes)
    assert "win the ko twice" in joined
    assert "not in atari" in joined


def test_rectangular_six_in_the_corner_two_outside_liberties_is_alive():
    classified = classify_points(
        RECT_SIX_CORNER, location="corner", outside_liberties=2
    )
    assert classified.status == "alive"
    assert classified.stones_to_kill == 2
    assert classified.local_result == "alive"
    assert any("oshitsubushi" in note for note in classified.notes)


def test_rectangular_six_in_the_corner_without_ol_is_not_centre_alive():
    classified = classify_points(RECT_SIX_CORNER, location="corner")
    assert classified.status != "alive"
    assert classified.local_result == "depends on outside liberties"


def test_rectangular_eight_in_the_corner_zero_ol_is_hyperactive():
    # SL RectangularEightInTheCorner: 0 OL hyperactive; sente seki / 10k-year ko.
    classified = classify_points(
        RECT_EIGHT_CORNER, location="corner", outside_liberties=0
    )
    assert classified.name == "rectangular eight"
    assert classified.size == 8
    assert classified.status == "unsettled"
    assert classified.status != "alive"
    assert "hyperactive" in classified.local_result
    assert infer_location(RECT_EIGHT_CORNER, 19) == "corner"


def test_rectangular_eight_in_the_corner_one_ol_is_alive_with_seven_points():
    classified = classify_points(
        RECT_EIGHT_CORNER, location="corner", outside_liberties=1
    )
    assert classified.status == "alive"
    assert classified.local_result == "alive with 7 points"
    assert any("oiotoshi" in note for note in classified.notes)


def test_rectangular_eight_in_the_centre_stays_alive():
    classified = classify_points(RECT_EIGHT_CORNER, location="center")
    assert classified.status == "alive"
    assert classified.name == "rectangular eight"


def test_square_nine_in_the_corner_zero_ol_is_sente_seki():
    # SL SquareNineInTheCorner: 0 OL, vital point a; tenuki → bulky-five death.
    classified = classify_points(
        SQUARE_NINE_CORNER, location="corner", outside_liberties=0
    )
    assert classified.name == "square nine"
    assert classified.size == 9
    assert classified.status == "unsettled"
    assert classified.vital_points == ((1, 1),)
    assert classified.local_result == "sente seki; tenuki dies to bulky five"
    joined = " ".join(classified.notes)
    assert "bulky five" in joined
    assert infer_location(SQUARE_NINE_CORNER, 19) == "corner"


def test_square_nine_in_the_corner_one_ol_is_gote_seki():
    classified = classify_points(
        SQUARE_NINE_CORNER, location="corner", outside_liberties=1
    )
    assert classified.status == "unsettled"
    assert classified.local_result == "gote seki"


def test_square_nine_in_the_corner_two_ol_seki_attempt_fails():
    classified = classify_points(
        SQUARE_NINE_CORNER, location="corner", outside_liberties=2
    )
    assert classified.status == "alive"
    assert classified.local_result == "alive; seki attempt fails"


def test_square_nine_in_the_centre_is_alive():
    classified = classify_points(SQUARE_NINE_CORNER)
    assert classified.status == "alive"
    assert classified.name == "square nine"


def test_square_four_in_the_corner_has_three_liberties_not_five():
    centre = classify_points(SQUARE_FOUR_CORNER)
    corner = classify_points(SQUARE_FOUR_CORNER, location="corner")
    assert centre.status == "dead"
    assert centre.effective_liberties == 5
    assert corner.status == "dead"
    assert corner.effective_liberties == 3
    assert any("3 liberties, not 5" in note for note in corner.notes)
    assert any("leaves 2" in note for note in corner.notes)


def test_bulky_five_corner_orientations_match_liberty_race_counts():
    shrinks = classify_points(BULKY_FIVE_CORNER_SHRINKS, location="corner")
    stays = classify_points(BULKY_FIVE_CORNER_STAYS_BIG, location="corner")
    centre = classify_points(BULKY_FIVE_CORNER_SHRINKS)
    assert centre.effective_liberties == 8
    assert shrinks.name == "bulky five"
    assert shrinks.effective_liberties == 3
    assert shrinks.local_result == "small after exchange; 3 vs 5"
    assert stays.name == "bulky five"
    assert stays.effective_liberties == 7
    assert stays.local_result == "big eye; 7 vs 5"


def test_six_point_corner_eye_counts_six_not_eleven():
    classified = classify_points(SIX_POINT_CORNER, location="corner")
    centre = classify_points(SIX_POINT_CORNER)
    living = classify_points(LIVING_SIX_CORNER, location="corner")
    living_centre = classify_points(LIVING_SIX_CORNER)
    assert classified.size == 6
    assert classified.name == "rabbity six"
    assert classified.status == "unsettled"
    assert classified.effective_liberties == 6
    assert centre.effective_liberties == 12
    assert living.effective_liberties == 6
    assert living.local_result == "6 liberties, not 11"
    assert living_centre.effective_liberties == 12


def test_bent_four_in_the_corner_with_two_outside_liberties_is_alive():
    bent = [(0, 0), (1, 0), (2, 0), (2, 1)]
    alive = classify_points(bent, location="corner", outside_liberties=2)
    ko = classify_points(bent, location="corner", outside_liberties=1)
    assert alive.status == "alive"
    assert ko.status == "unsettled"


def test_twisted_four_in_the_corner_follows_bent_four_outside_liberty_split():
    # SL TwistedFourInTheCorner: same logic as bent four in the corner.
    # Fewer than two outside liberties → ko; ≥2 → alive.
    twisted = [(0, 0), (0, 1), (1, 1), (1, 2)]
    zero = classify_points(twisted, location="corner", outside_liberties=0)
    one = classify_points(twisted, location="corner", outside_liberties=1)
    two = classify_points(twisted, location="corner", outside_liberties=2)
    centre = classify_points(twisted)
    assert centre.name == "twisted four"
    assert centre.status == "alive"
    assert zero.name == "twisted four"
    assert zero.status == "unsettled"
    assert zero.local_result == "ko"
    assert one.status == "unsettled"
    assert one.local_result == "ko"
    assert two.status == "alive"
    assert two.local_result == "alive"
