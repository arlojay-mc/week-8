"""
Author: Arlo Virta
Date: 2025-10-19
Description: Generates a list of random numbers of the user's length and displays it in different ways
"""

import random

def get_integer_input(prompt, minimum):
    while True:
        try:
            parsed = int(input(prompt))

            if parsed > minimum: return parsed
        except ValueError: # will also catch KeyboardInterrupt otherwise
            pass

        # If not thrown or returned
        print(f"Please enter a valid whole number greater than {minimum}!")

def main():
    integers = list()

    count = get_integer_input("Number of integers to generate (greater than 0)- ", 0)

    for i in range(0, count):
        integers.append(random.randint(0, 100))

    integers.sort()
    print("\nDataset, sorted:")
    print(integers)

    print("\nDataset, sorted, shortcut-printed:")
    print(*integers, sep=", ")

    print("\nSum: ")
    print(*integers, sep=" + ", end="")
    print(f" = {sum(integers)}")

    print(f"\nRange: {min(integers)} to {max(integers)}")

main()