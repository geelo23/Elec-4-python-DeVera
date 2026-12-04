# Full Name: De Vera, John Angelo
# Section: IV-BSIT C
# Activity: P6

from functools import lru_cache


# Base case: 0! is 1. Recursive call: n * factorial(n - 1).
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is defined here only for non-negative integers.")
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: fibonacci(0) is 0 and fibonacci(1) is 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 0:
        raise ValueError("Fibonacci is defined here only for non-negative integers.")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: sum_numbers(0) is 0. Recursive call: n + sum_numbers(n - 1).
def sum_numbers(n):
    if n < 0:
        raise ValueError("Enter a non-negative integer.")
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base case: an empty list has no match. Recursive call: search the remaining list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_non_negative_integer(prompt):
    try:
        value = int(input(prompt))
    except ValueError:
        print("Please enter a whole number.")
        return None
    if value < 0:
        print("Please enter zero or a positive whole number.")
        return None
    return value


def main():
    print("RECURSION TOOLKIT")
    while True:
        print(
            "\n1. Factorial\n2. Fibonacci sequence\n3. Sum from 1 to n"
            "\n4. Search a list\n5. Exit"
        )
        choice = input("Choose: ").strip()
        if choice == "1":
            number = read_non_negative_integer("Enter n: ")
            if number is not None:
                print(f"{number}! = {factorial(number)}")
        elif choice == "2":
            number = read_non_negative_integer("How many terms? ")
            if number is not None:
                terms = [fibonacci(index) for index in range(number)]
                print("First", number, "terms:", terms)
                if number:
                    print(f"Fibonacci number at index {number - 1}: {terms[-1]}")
        elif choice == "3":
            number = read_non_negative_integer("Enter n: ")
            if number is not None:
                print(f"Sum from 1 to {number}: {sum_numbers(number)}")
        elif choice == "4":
            items = input("Enter list values separated by commas: ").split(",")
            items = [item.strip() for item in items if item.strip()]
            target = input("Enter the value to search for: ").strip()
            print("Found." if search(items, target) else "Not found.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid menu selection.")


if __name__ == "__main__":
    main()
