import bisect


def longest_increasing(nums):
    """Length of the longest strictly increasing subsequence.

    Patience sorting (research notes: "Longest Increasing Subsequence:
    Patience Sorting"): tails[k] is the smallest possible tail of an
    increasing subsequence of length k+1. bisect_left enforces strictness,
    since an equal value replaces the existing tail instead of extending it.
    O(n log n) overall. The C-implemented bisect keeps per-element overhead
    low in CPython, which is why it beats a Fenwick tree over ranks here.
    """
    tails = []
    append = tails.append
    bl = bisect.bisect_left
    for x in nums:
        i = bl(tails, x)
        if i == len(tails):
            append(x)
        else:
            tails[i] = x
    return len(tails)
