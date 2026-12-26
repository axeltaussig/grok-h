from exact_math.eyes import classify_points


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
