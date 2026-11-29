from typing import List


def count_pairs(nums: List[int], target: int) -> int:
    """Return the number of index pairs i < j with nums[i] + nums[j] == target.

    Sorts the values, then scans with two pointers from both ends. When the
    sum matches, the runs of equal values at each pointer are counted
    combinatorially: C(m, 2) for a run paired with itself, or ca * cb for
    two distinct values. Runs are skipped wholesale, so each element is
    visited a constant number of times after sorting.

    Time: O(n log n) for the sort, O(n) for the scan. Extra space: O(1)
    beyond the sorted copy.
    """
    vals = sorted(nums)
    lo, hi = 0, len(vals) - 1
    total = 0
    while lo < hi:
        s = vals[lo] + vals[hi]
        if s < target:
            lo += 1
        elif s > target:
            hi -= 1
        else:
            a = vals[lo]
            b = vals[hi]
            if a == b:
                # Sorted and endpoints equal, so every value in [lo, hi] is equal.
                m = hi - lo + 1
                total += m * (m - 1) // 2
                break
            # Extend the run of `a` upward from lo and the run of `b` downward from hi.
            i = lo
            while i < hi and vals[i] == a:
                i += 1
            ca = i - lo
            j = hi
            while j > lo and vals[j] == b:
                j -= 1
            cb = hi - j
            total += ca * cb
            lo, hi = i, j
    return total
