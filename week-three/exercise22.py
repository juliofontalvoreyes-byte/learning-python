def prime_factors(n):
    if n < 2:
        return []

    result = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            n //= divisor
            result.append(divisor)
        divisor += 1
    if n > 1:
        result.append(n)
    return result

def count_prime_factors(n):
    return len(prime_factors(n))

def largest_prime_factor(n):
    list_of_factors = prime_factors(n)
    if not list_of_factors:
        return 0
    return list_of_factors[-1]

def product(numbers):
    total = 1
    for number in numbers:
        total *= number
    return total

for i in range(1, 1001):
    assert product(prime_factors(i)) == i


assert prime_factors(12) == [2, 2, 3]
assert prime_factors(360) == [2, 2, 2, 3, 3, 5]
assert prime_factors(7) == [7]
assert prime_factors(13195) == [5, 7, 13, 29]
assert prime_factors(600851475143) == [71, 839, 1471, 6857]
assert prime_factors(1000000007) == [1000000007]
assert prime_factors(1) == []
assert prime_factors(0) == []

assert count_prime_factors(360) == 6
assert count_prime_factors(1) == 0
assert largest_prime_factor(13195) == 29
assert largest_prime_factor(1) == 0

assert product([2, 2, 2, 3, 3, 5]) == 360
assert product([7]) == 7
assert product([]) == 1
