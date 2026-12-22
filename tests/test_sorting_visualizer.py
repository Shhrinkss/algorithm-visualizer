import pytest

from src.sorting_visualizer import SORTING_ALGORITHMS, render_bars

CASES = [
    [],
    [1],
    [3, 1, 2],
    [5, 5, 1, 5, 2],
    [9, 7, 5, 3, 1],
    [1, 2, 3, 4],
    [4, 4, 4, 4],
]


@pytest.mark.parametrize("algorithm", SORTING_ALGORITHMS.values())
@pytest.mark.parametrize("values", CASES)
def test_steps_start_and_end_correctly(algorithm, values):
    steps = algorithm(values)
    assert steps[0] == values            # first snapshot is the input
    assert steps[-1] == sorted(values)   # last snapshot is sorted
    # Every snapshot must contain the same values, just reordered.
    for step in steps:
        assert sorted(step) == sorted(values)


@pytest.mark.parametrize("algorithm", SORTING_ALGORITHMS.values())
def test_input_is_not_changed(algorithm):
    values = [3, 1, 2]
    algorithm(values)
    assert values == [3, 1, 2]


def test_render_bars():
    output = render_bars([3, 1])
    assert output == "  3 | ███\n  1 | █"
    assert render_bars([]) == "(empty)"
    with pytest.raises(ValueError):
        render_bars([-1])
