# Day 1: FizzBuzz

Print numbers from 1 to 100, replacing multiples of 3 with "Fizz",
multiples of 5 with "Buzz", and multiples of both with "FizzBuzz".

## How it works

`fizzbuzz_value(n)` checks divisibility by 15 first (both 3 and 5),
then by 3, then by 5, and otherwise returns the number itself as a string.
`fizzbuzz(limit)` builds the full list for 1..limit.

## Run

```bash
python3 day-01/fizzbuzz.py
```

The script runs a few `assert` self-tests first, then prints the
1..100 FizzBuzz sequence.
