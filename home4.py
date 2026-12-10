def fibonacci(term_index):
    """Return the Fibonacci number at 0-based position term_index."""
    if term_index == 0:
        return 0
    if term_index == 1:
        return 1
    return fibonacci(term_index - 1) + fibonacci(term_index - 2)


def print_fibonacci_series(n):
    """Print the first n terms of the Fibonacci series."""
    if n <= 0:
        print("Please enter a positive integer greater than 0.")
        return

    series = [str(fibonacci(i)) for i in range(n)]
    print(", ".join(series))


# Get the number of terms from the user
try:
    terms = int(input("Enter the number of terms (n): "))
    print_fibonacci_series(terms)
except ValueError:
    print("Please enter a valid integer.")