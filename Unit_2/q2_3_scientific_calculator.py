# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math
from datetime import datetime


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


class InvalidLogError(Exception):
    """Raised when logarithm of a non-positive number is requested."""


history = []
stats = {"attempted": 0, "successful": 0, "failed": 0}


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b


def div(a, b):
    return a / b                             # may raise ZeroDivisionError


def power(a, b):
    return math.pow(a, b)                    # may raise OverflowError / ValueError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(a)


def log(a):
    if a <= 0:
        raise InvalidLogError("Logarithm needs a positive number")
    return math.log10(a)


def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"1": ("Addition", add, "+"), "2": ("Subtraction", sub, "-"),
          "3": ("Multiplication", mul, "*"), "4": ("Division", div, "/"),
          "5": ("Power", power, "^")}
UNARY = {"6": ("Square root", sqrt), "7": ("Log base 10", log),
         "8": ("sin (degrees)", sin), "9": ("cos (degrees)", cos),
         "10": ("tan (degrees)", tan)}


def show_menu():
    print("\n===== SCIENTIFIC CALCULATOR =====")
    for k, (name, *_ ) in BINARY.items():
        print(f"{k:>2}. {name}")
    for k, (name, _) in UNARY.items():
        print(f"{k:>2}. {name}")
    print("11. Show history")
    print(" 0. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "11":
            if not history:
                print("  History is empty.")
            for i, h in enumerate(history, 1):
                print(f"  {i}. [{h['time']}] {h['expr']} = {h['result']}")
            continue
        if choice not in BINARY and choice not in UNARY:
            print("  Invalid choice.")
            continue

        stats["attempted"] += 1
        try:
            if choice in BINARY:
                name, func, sym = BINARY[choice]
                a = float(input("First number : "))
                b = float(input("Second number: "))
                result = func(a, b)
                expr = f"{a} {sym} {b}"
            else:
                name, func = UNARY[choice]
                a = float(input("Number: "))
                result = round(func(a), 10)
                expr = f"{name}({a})"
        except ValueError as e:
            print(f"  ValueError: invalid input or math domain error ({e})")
            stats["failed"] += 1
        except ZeroDivisionError:
            print("  ZeroDivisionError: cannot divide by zero")
            stats["failed"] += 1
        except OverflowError:
            print("  OverflowError: result too large to compute")
            stats["failed"] += 1
        except (NegativeSqrtError, InvalidLogError) as e:
            print(f"  Custom error: {e}")
            stats["failed"] += 1
        else:
            print(f"  Result: {expr} = {result}")
            history.append({"time": datetime.now().strftime("%H:%M:%S"),
                            "expr": expr, "result": result})
            stats["successful"] += 1
        finally:
            print(f"  [Audit] attempted={stats['attempted']} "
                  f"successful={stats['successful']} failed={stats['failed']}")


if __name__ == "__main__":
    main()
