# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)              # explicit type casting str -> int
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):          # nested loop
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice! Try again.")
            continue                        # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                           # exit the program

        if choice == "1":
            n = get_int("Enter a number (>= 2): ", 2)
            print(f"Prime check : {n} is {'a prime' if is_prime(n) else 'NOT a prime'} number")
            print(f"Prime factors of {n}: {' x '.join(map(str, prime_factors(n)))}")
        elif choice == "2":
            n = get_int("Enter a number (>= 0): ", 0)
            print(f"{n} is {'an' if is_armstrong(n) else 'NOT an'} Armstrong number")
            print(f"{n} is {'a' if is_palindrome(n) else 'NOT a'} Palindrome")
        elif choice == "3":
            a = get_int("Enter first number (>= 1): ", 1)
            b = get_int("Enter second number (>= 1): ", 1)
            g = gcd(a, b)
            print(f"GCD({a}, {b}) = {g}")
            print(f"LCM({a}, {b}) = {a * b // g}")
        elif choice == "4":
            rows = get_int("Number of rows (1-15): ", 1)
            pyramid(min(rows, 15))
        elif choice == "5":
            pass                            # placeholder for a future option


if __name__ == "__main__":
    main()
