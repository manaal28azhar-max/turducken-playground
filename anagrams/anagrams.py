from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:
    """Return anagram groups, each sorted, with the list of groups sorted.

    Strategy: sort the input once so every bucket is filled in sorted order,
    then key each word by its sorted-letter signature. Total cost is
    O(n log n + n * L log L), where L is the average word length.
    Groups are disjoint, so sorting the list of groups orders them by
    their first (smallest) element.
    """
    buckets: defaultdict[str, list[str]] = defaultdict(list)
    for w in sorted(words):
        buckets[''.join(sorted(w))].append(w)
    groups = list(buckets.values())
    groups.sort()
    return groups
