#!/usr/bin/env python3
"""FizzBuzz — the classic with customizable rules."""
import sys
def fizzbuzz(n, rules=None):
    if rules is None: rules = [(3,"Fizz"),(5,"Buzz")]
    for i in range(1, n+1):
        s = "".join(w for d, w in rules if i % d == 0)
        print(s or i)
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    fizzbuzz(n)
