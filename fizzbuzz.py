#!/usr/bin/env python3
"""fizzbuzz - Configurable FizzBuzz generator. Zero deps."""
import sys
def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    rules = []
    i = 2
    while i < len(sys.argv) - 1:
        rules.append((int(sys.argv[i]), sys.argv[i+1]))
        i += 2
    if not rules: rules = [(3, "Fizz"), (5, "Buzz")]
    for x in range(1, n+1):
        s = "".join(word for div, word in rules if x % div == 0)
        print(s or x)
if __name__ == "__main__": main()
