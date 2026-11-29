def longest_palindrome(s: str) -> str:
    """Return the longest palindromic substring of ``s``.

    Uses Manacher's algorithm (O(n) time, O(n) space). Ties are broken in
    favour of the leftmost palindrome: centers are scanned left to right and
    only a strictly longer palindrome replaces the current best, and for
    equal lengths a smaller center always implies a smaller start.
    """
    n = len(s)
    if n == 0:
        return s

    # Interleave separators so odd and even palindromes share one treatment.
    # In t, a palindrome of radius p[i] around index i has length p[i] in s.
    t = '#' + '#'.join(s) + '#'
    m = len(t)
    p = [0] * m
    c = r = 0  # center and right edge of the rightmost palindrome found so far
    for i in range(m):
        k = min(r - i, p[2 * c - i]) if i < r else 0
        while i - k - 1 >= 0 and i + k + 1 < m and t[i - k - 1] == t[i + k + 1]:
            k += 1
        p[i] = k
        if i + k > r:
            c, r = i, i + k

    best_len = 0
    best_start = 0
    for i in range(m):
        length = p[i]
        if length > best_len:
            best_len = length
            best_start = (i - length) // 2
    return s[best_start:best_start + best_len]
