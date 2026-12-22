"""Sorting algorithms that return step-by-step snapshots.

Each function returns a list of lists: the starting list, then a copy
of the list after every interesting change, ending with the sorted
list. Returning snapshots (instead of printing inside the algorithm)
means I can test the sorting logic without capturing terminal output,
and the CLI just prints the snapshots one by one.
"""


def _snapshot(steps, values):
    # Skip a snapshot if nothing changed since the last one.
    if not steps or steps[-1] != values:
        steps.append(list(values))


def bubble_sort_steps(values):
    result = list(values)
    steps = [list(result)]
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
                _snapshot(steps, result)
        if not swapped:
            break
    _snapshot(steps, result)
    return steps


def insertion_sort_steps(values):
    result = list(values)
    steps = [list(result)]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
        _snapshot(steps, result)
    _snapshot(steps, result)
    return steps


def merge_sort_steps(values):
    result = list(values)
    steps = [list(result)]

    def sort(low, high):
        # Sort result[low:high] in place.
        if high - low <= 1:
            return
        middle = (low + high) // 2
        sort(low, middle)
        sort(middle, high)
        merged = []
        i, j = low, middle
        while i < middle and j < high:
            if result[i] <= result[j]:
                merged.append(result[i])
                i += 1
            else:
                merged.append(result[j])
                j += 1
        merged.extend(result[i:middle])
        merged.extend(result[j:high])
        result[low:high] = merged
        _snapshot(steps, result)

    sort(0, len(result))
    _snapshot(steps, result)
    return steps


def quick_sort_steps(values):
    result = list(values)
    steps = [list(result)]

    def sort(low, high):
        # Sort result[low:high] in place, using the middle value as
        # the pivot (moved to the end first for Lomuto partitioning).
        if high - low <= 1:
            return
        middle = (low + high - 1) // 2
        result[middle], result[high - 1] = result[high - 1], result[middle]
        pivot = result[high - 1]
        # Everything at or left of `store` is smaller than the pivot.
        store = low
        for i in range(low, high - 1):
            if result[i] < pivot:
                if i != store:
                    result[i], result[store] = result[store], result[i]
                    _snapshot(steps, result)
                store += 1
        if store != high - 1:
            result[store], result[high - 1] = result[high - 1], result[store]
            _snapshot(steps, result)
        sort(low, store)
        sort(store + 1, high)

    sort(0, len(result))
    _snapshot(steps, result)
    return steps


SORTING_ALGORITHMS = {
    "bubble": bubble_sort_steps,
    "insertion": insertion_sort_steps,
    "merge": merge_sort_steps,
    "quick": quick_sort_steps,
}


def render_bars(values, max_width=40):
    """Draw values as horizontal bars, one per line.

    Example:
        5 | █████
        2 | ██
    """
    if any(value < 0 for value in values):
        raise ValueError("bars can only be drawn for non-negative values")
    if not values:
        return "(empty)"
    largest = max(values)
    lines = []
    for value in values:
        if largest > max_width:
            # Scale long bars down so they still fit in the terminal.
            width = round(value / largest * max_width)
        else:
            width = value
        lines.append(f"{value:>3} | {'█' * width}")
    return "\n".join(lines)
