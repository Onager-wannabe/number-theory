"""Example usage of the Sieve of Eratosthenes."""

from number_theory import sieve_of_eratosthenes


def main() -> None:
    limit = 100
    primes = sieve_of_eratosthenes(limit)

    print(f"Prime numbers up to {limit}:")
    print(primes)
    print(f"Number of primes: {len(primes)}")


if __name__ == "__main__":
    main()
