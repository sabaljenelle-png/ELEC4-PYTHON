
# Name: JENELLE M. SABAL
# Section: IV-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: November 20, 2026


# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Base case: If n is 0, return 0; if n is 1, return 1.
# Recursive call: Add fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Search the remaining list using items[1:].
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Recursive helper function to display the first n Fibonacci terms.
def display_fibonacci_terms(count, current=0):
    if current >= count:
        return

    print(fibonacci(current), end=" ")

    display_fibonacci_terms(count, current + 1)


def get_non_negative_integer(prompt):
    """Ask for a non-negative whole number."""
    while True:
        try:
            number = int(input(prompt))

            if number < 0:
                print("Please enter zero or a positive whole number.")
            else:
                return number

        except ValueError:
            print("Invalid input! Please enter a whole number.")


def run_factorial():
    print("\n========== FACTORIAL ==========")

    n = get_non_negative_integer("Enter a non-negative integer: ")

    print(f"Factorial of {n} is {factorial(n)}")


def run_fibonacci():
    print("\n========== FIBONACCI ==========")

    n = get_non_negative_integer(
        "Enter how many Fibonacci terms to display: "
    )

    if n == 0:
        print("There are no terms to display.")
        return

    print(f"\nFirst {n} Fibonacci terms:")
    display_fibonacci_terms(n)

    print()

    # The nth Fibonacci number uses zero-based indexing.
    print(f"Fibonacci number at index {n - 1}: {fibonacci(n - 1)}")


def run_sum():
    print("\n========== SUM OF NUMBERS ==========")

    n = get_non_negative_integer("Enter a non-negative integer: ")

    print(f"Sum of numbers from 1 to {n} is {sum_numbers(n)}")


def run_search():
    print("\n========== RECURSIVE SEARCH ==========")

    user_input = input(
        "Enter list items separated by commas: "
    )

    items = [item.strip() for item in user_input.split(",")]

    target = input("Enter the value to search for: ").strip()

    result = search(items, target)

    if result:
        print(f"'{target}' was found in the list.")
        print("Search result: True")
    else:
        print(f"'{target}' was not found in the list.")
        print("Search result: False")


def display_menu():
    print("\n========== RECURSION TOOLKIT ==========")
    print("[1] Factorial")
    print("[2] Fibonacci")
    print("[3] Sum of Numbers")
    print("[4] Recursive Search")
    print("[5] Exit")
    print("=======================================")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            run_factorial()

        elif choice == "2":
            run_fibonacci()

        elif choice == "3":
            run_sum()

        elif choice == "4":
            run_search()

        elif choice == "5":
            print("\nThank you for using the Recursion Toolkit!")
            print("Program ended.")
            break

        else:
            print("\nInvalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
