"""Day 1: FizzBuzz.

Print numbers from 1 to 100, replacing multiples of 3 with "Fizz",
multiples of 5 with "Buzz", and multiples of both with "FizzBuzz".
"""


def fizzbuzz_value(n: int) -> str:
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def fizzbuzz(limit: int = 100) -> list[str]:
    return [fizzbuzz_value(n) for n in range(1, limit + 1)]


if __name__ == "__main__":
    # Self-tests
    assert fizzbuzz_value(1) == "1"
    assert fizzbuzz_value(3) == "Fizz"
    assert fizzbuzz_value(5) == "Buzz"
    assert fizzbuzz_value(15) == "FizzBuzz"
    assert fizzbuzz_value(30) == "FizzBuzz"
    assert fizzbuzz(15) == [
        "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
        "11", "Fizz", "13", "14", "FizzBuzz",
    ]
    print("\n".join(fizzbuzz()))
