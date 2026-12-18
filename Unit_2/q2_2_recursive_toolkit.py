# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0          # global variable tracking operations executed


def track():
    global total_operations
    total_operations += 1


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
    total_operations_local = 100            # local variable (different from global)
    print(f"  Local variable inside function  : {total_operations_local}")
    print(f"  Global total_operations         : {total_operations}")


def read_numbers(prompt):
    while True:
        try:
            return [float(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Please enter only numbers separated by spaces.")


def recursion_menu():
    while True:
        try:
            n = int(input("Enter a non-negative integer (<= 25): "))
            if 0 <= n <= 25:
                break
        except ValueError:
            pass
        print("  Invalid input.")
    print(f"Fibonacci sequence: {[fibonacci(i) for i in range(n + 1)]}")
    print(f"Factorial of {n}  : {factorial(n)}")
    nums = sorted(int(x) for x in read_numbers("Enter list of numbers: "))
    print(f"Recursive sum of list: {list_sum(nums)}")
    target = int(read_numbers("Number to binary-search: ")[0])
    idx = binary_search(nums, target)
    print(f"Sorted list: {nums}")
    print(f"Found at index {idx}" if idx != -1 else "Not found")


def args_menu():
    print(greet("Asha"))                                           # defaults
    print(greet("Ravi", "Good morning"))                           # positional
    print(greet(punctuation="!!!", name="Meena", greeting="Hi"))   # keyword args
    scope_demo()


def pipeline_menu():
    data = read_numbers("Enter list of numbers (can include negatives): ")
    track()
    positives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, positives))
    discounted = list(map(lambda x: round(x * 0.9, 2), positives))
    squared = list(map(lambda x: x ** 2, positives))
    print(f"Original            : {data}")
    print(f"Negatives removed   : {positives}")
    print(f"Evens extracted     : {evens}")
    print(f"10% discounted      : {discounted}")
    print(f"Squared values      : {squared}")


def main():
    while True:
        print("\n===== FUNCTIONAL TOOLKIT =====")
        print("1. Recursive functions")
        print("2. Default / keyword arguments & scope")
        print("3. Lambda - filter - map pipeline")
        print("0. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            recursion_menu()
        elif choice == "2":
            args_menu()
        elif choice == "3":
            pipeline_menu()
        elif choice == "0":
            print(f"Total operations executed this session: {total_operations}")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
