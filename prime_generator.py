import math
import argparse

def is_prime(num):
    """Check if a number is prime."""
    if num <= 1:
        return False
    elif num <= 3:
        return True
    elif num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_primes_naive(start, end):
    """Generate prime numbers using a naive approach."""
    primes = [num for num in range(start, end+1) if is_prime(num)]
    return primes

def generate_primes_optimized(start, end):
    """Generate prime numbers using optimized approach."""
    primes = []
    for num in range(max(2, start), end+1):
        if all(num % i != 0 for i in range(2, int(math.sqrt(num)) + 1)):
            primes.append(num)
    return primes

def main():
    parser = argparse.ArgumentParser(description="Generate prime numbers in a given range.")
    parser.add_argument("start", type=int, help="Start of the range")
    parser.add_argument("end", type=int, help="End of the range")
    parser.add_argument("--strategy", choices=['naive', 'optimized'], default='optimized', help="Prime generation strategy")
    args = parser.parse_args()

    if args.start < 0 or args.end < 0 or args.start > args.end:
        print("Invalid input. Please provide valid positive integers with start less than or equal to end.")
        return

    if args.strategy == 'naive':
        primes = generate_primes_naive(args.start, args.end)
    else:
        primes = generate_primes_optimized(args.start, args.end)

    print("Prime numbers between {} and {}: {}".format(args.start, args.end, primes))

if __name__ == "__main__":
    main()
