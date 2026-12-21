def prime_numbers(numbers):
    result = []

    for n in numbers:
        if n > 1:
            prime = True

            for i in range(2, n):
                if n % i == 0:
                    prime = False

            if prime:
                result.append(n)

    return result

numbers = [2, 4, 5, 8, 11, 15, 17, 20]

print(prime_numbers(numbers))
