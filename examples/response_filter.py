"""Exact finite example. Both players minimize two objectives at fixed x."""

# Each response has two cost vectors, one for the follower and one for the leader.
RESPONSES = {
    "P": ((1, 6), (2, 8)),
    "Q": ((3, 3), (4, 4)),
    "R": ((6, 1), (8, 2)),
    "D": ((5, 5), (1, 1)),
}


def dominates(a, b):
    """Pareto dominance for minimization. Tied costs keep both decisions."""
    return all(x <= y for x, y in zip(a, b)) and any(x < y for x, y in zip(a, b))


def efficient(responses, level):
    return {
        key: pair for key, pair in responses.items()
        if not any(dominates(other[level], pair[level]) for other in responses.values())
    }


def hypervolume(points, ref=(10, 10)):
    """Area of the union of the rectangles between each point and ref."""
    area, ceiling = 0, ref[1]
    for x, y in sorted(points):
        if x < ref[0] and y < ceiling:
            area += (ref[0] - x) * (ceiling - y)
            ceiling = y
    return area


if __name__ == "__main__":
    lower = efficient(RESPONSES, 0)
    upper = efficient(lower, 1)
    unfiltered = efficient(RESPONSES, 1)
    wrong = hypervolume(pair[1] for pair in unfiltered.values())
    valid = hypervolume(pair[1] for pair in upper.values())
    print("Ignoring the follower:", list(unfiltered), "HV =", wrong)
    print("Checking the follower first:", list(upper), "HV =", valid)
    assert set(unfiltered) == {"D"} and wrong == 81
    assert set(upper) == {"P", "Q", "R"} and valid == 44
