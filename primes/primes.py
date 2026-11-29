import math


def is_prime(k):
    if k < 2:
        return False
    for d in range(2, k):
        if k % d == 0:
            return False
    return True


def count_primes(n):
    """Number of primes strictly less than n.

    Sieve of Eratosthenes (research notes: cross off multiples starting at i*i
    for primes i up to sqrt(n)), restricted to odd numbers. Index j stands for
    the odd number 2j+1, so only odd composites are crossed off and 2 is
    counted separately. The final tally uses bytearray.count, which runs in C
    instead of summing one element at a time.
    """
    if n <= 2:
        return 0
    # Odd numbers below n are 1, 3, ..., so there are n // 2 of them.
    m = n // 2
    sieve = bytearray([1]) * m
    sieve[0] = 0  # the number 1 is not prime
    for i in range(3, math.isqrt(n - 1) + 1, 2):
        if sieve[i // 2]:
            start = i * i
            # Multiples of i that are odd are spaced 2*i apart, which is
            # index step i in the odd-only array.
            sieve[start // 2::i] = bytes(len(range(start // 2, m, i)))
    return 1 + sieve.count(1)
