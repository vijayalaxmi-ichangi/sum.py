from sum import fibonacci, sum_fibonacci

def test_fibonacci_basic():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(3) == 2
    assert fibonacci(5) == 5
    assert fibonacci(7) == 13


def test_sum_fibonacci_basic():
    # Sum of: 0,1,1,2,3,5,8 = 20
    assert sum_fibonacci(7) == 20

    # Smaller tests
    assert sum_fibonacci(1) == 0
    assert sum_fibonacci(2) == 1
    assert sum_fibonacci(3) == 2


def test_sum_fibonacci_zero():
    assert sum_fibonacci(0) == 0


def test_fibonacci_negative():
    # Your function currently returns n for n <= 1
    # So for negative numbers it returns the same
    assert fibonacci(-1) == -1
    assert fibonacci(-5) == -5
