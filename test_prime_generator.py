import unittest
from prime_generator import generate_primes_naive, generate_primes_optimized

class TestPrimeGenerator(unittest.TestCase):
    def test_generate_primes_naive(self):
        self.assertEqual(generate_primes_naive(1, 10), [2, 3, 5, 7])
        self.assertEqual(generate_primes_naive(20, 30), [23, 29])
        self.assertEqual(generate_primes_naive(11, 20), [11, 13, 17, 19])
        self.assertEqual(generate_primes_naive(0, 10), [2, 3, 5, 7])
        self.assertEqual(generate_primes_naive(10, 0), [])

    def test_generate_primes_optimized(self):
        self.assertEqual(generate_primes_optimized(1, 10), [2, 3, 5, 7])
        self.assertEqual(generate_primes_optimized(20, 30), [23, 29])
        self.assertEqual(generate_primes_optimized(11, 20), [11, 13, 17, 19])
        self.assertEqual(generate_primes_optimized(0, 10), [2, 3, 5, 7])
        self.assertEqual(generate_primes_optimized(10, 0), [])

if __name__ == "__main__":
    unittest.main()
