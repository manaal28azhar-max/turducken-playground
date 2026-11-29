from typing import Iterable, List, Sequence


def merge_intervals(items: Iterable[Sequence[float]]) -> List[List[float]]:
    """Merge overlapping or touching closed intervals and return them sorted.

    Sorts the intervals by start, then sweeps once, extending the current
    interval whenever the next start is <= the current end (touching counts).
    Runs in O(n log n) time and O(n) extra space.

    Micro-optimization: build (start, end) tuples once and use the native
    tuple sort (same ordering as key=(x[0], x[1])), avoiding per-item list
    copies and key-function overhead. Reversed intervals such as [3, 1] are
    kept as-is, so merge_intervals([[3, 1]]) == [[3, 1]].
    """
    pairs = [(x[0], x[1]) for x in items]
    pairs.sort()
    merged: List[List[float]] = []
    append = merged.append
    for start, end in pairs:
        if merged and start <= merged[-1][1]:
            if end > merged[-1][1]:
                merged[-1][1] = end
        else:
            append([start, end])
    return merged
