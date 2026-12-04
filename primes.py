def is_prime(k):
    if k < 2:
        return False
    for d in range(2, k):
        if k % d == 0:
            return False
    return True


def count_primes(n):
    """Number of primes strictly less than n."""
    if n <= 2:
        return 0
    # Sieve of Eratosthenes (O(n log log n)), per the research notes:
    # a bytearray with slice assignment for a big constant-factor win.
    sieve = bytearray([1]) * n
    sieve[0] = 0
    sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            # Mark multiples of i starting at i*i as composite.
            sieve[i * i::i] = bytes(len(range(i * i, n, i)))
    # sieve.count(1) is implemented in C and is very fast.
    return sieve.count(1)
