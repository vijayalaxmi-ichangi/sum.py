def fibonacci(n):
    """Return the nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_fibonacci(N):
    """Return the sum of the first N Fibonacci numbers."""
    total = 0
    for i in range(N):
        total += fibonacci(i)
    return total


# Main program
N = 7
print("Sum of first", N, "Fibonacci numbers is:", sum_fibonacci(N))
