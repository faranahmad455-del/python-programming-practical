# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0  # global: total operations executed


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    return f"{greeting}, {name}{punctuation}"


def scope_demo():
    track()
    x = "local x"  # local scope

    def inner():
        nonlocal x
        x = "modified by inner()"

    inner()
    return x


# ---------- (c) Functional pipeline ----------
def pipeline(data):
    track()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))
    squared = list(map(lambda x: x ** 2, cleaned))
    return cleaned, evens, discounted, squared


def read_numbers(prompt):
    return [float(x) if "." in x else int(x) for x in input(prompt).replace(",", " ").split()]


def main():
    while True:
        print("\n===== MENU =====")
        print("1. Recursive functions")
        print("2. Arguments & scope demo")
        print("3. Data transformation pipeline")
        print("4. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            n = int(input("Enter n (for Fibonacci / factorial): "))
            print("Fibonacci sequence:", [fibonacci(i) for i in range(n)])
            print(f"{n}! =", factorial(n))
            lst = read_numbers("Enter list of numbers: ")
            print("Recursive sum:", list_sum(lst))
            target = int(input("Binary search target: "))
            idx = binary_search(sorted(lst), target)
            print("Found at index" if idx != -1 else "Not found", idx if idx != -1 else "", "(in sorted list)")
        elif choice == "2":
            print(greet("Farhan"))
            print(greet("Farhan", "Namaste"))
            print(greet(punctuation="?", name="Farhan", greeting="Hi"))
            print("scope_demo():", scope_demo())
        elif choice == "3":
            data = read_numbers("Enter numbers (space separated, negatives allowed): ")
            cleaned, evens, disc, sq = pipeline(data)
            print("Without negatives :", cleaned)
            print("Even numbers      :", evens)
            print("10% discounted    :", disc)
            print("Squared           :", sq)
        elif choice == "4":
            print(f"Total operations executed: {operations_count}")
            break
        else:
            print("Invalid choice.")
            continue


if __name__ == "__main__":
    main()
