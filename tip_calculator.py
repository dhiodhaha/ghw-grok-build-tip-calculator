#!/usr/bin/env python3
"""Tip calculator: split a bill with tip across any number of people."""

def main():
    bill = float(input("Bill amount: "))
    tip_percent = float(input("Tip percent (e.g. 15): "))
    people = int(input("Number of people splitting: "))

    tip = bill * (tip_percent / 100)
    total = bill + tip
    per_person = total / people

    print(f"\nTip: {tip:.2f}")
    print(f"Total with tip: {total:.2f}")
    print(f"Each person pays: {per_person:.2f}")


if __name__ == "__main__":
    main()
