
def prime_factors(n):
    """Returns the prime factors of a given number n."""
    i = 2
    factors = []

    while i * i <= n:
        if n % i:
            i += 1
        else:
            n //= i
            factors.append(i)

    if n > 1:
        factors.append(n)

    return factors

print("Prime factors of 28:", prime_factors(28))