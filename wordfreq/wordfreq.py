import heapq
import re
from collections import Counter
from typing import List, Tuple

_WORD_RE = re.compile(r"[a-z']+")


def _rank_key(pair: Tuple[str, int]) -> Tuple[int, str]:
    """Sort key: highest count first, then alphabetical word."""
    return (-pair[1], pair[0])


def top_words(text: str, k: int) -> List[Tuple[str, int]]:
    """Return the k most common lowercase words as (word, count) pairs.

    Ties are broken alphabetically. Tokenisation and counting are a single
    linear pass (regex findall + Counter); selection uses a bounded heap, so
    the total cost is O(n + u log k), where n is the number of word tokens and
    u the number of distinct words.
    """
    counts = Counter(_WORD_RE.findall(text.lower()))
    if k >= 0:
        return heapq.nsmallest(k, counts.items(), key=_rank_key)
    # Negative k: preserve the original slice semantics (drop from the end).
    ranked = sorted(counts.items(), key=_rank_key)
    return ranked[:k]
