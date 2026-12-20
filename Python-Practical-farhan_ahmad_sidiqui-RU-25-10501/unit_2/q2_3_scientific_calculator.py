# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


class NonPositiveLogError(Exception):
    """Raised when logarithm of a non-positive number is requested."""


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b
    if op == "pow":
        return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        if a <= 0:
            raise NonPositiveLogError("Logarithm needs a positive number")
        return math.log(a)
    if op in ("sin", "cos", "tan"):
        return round(getattr(math, op)(math.radians(a)), 10)
    raise ValueError(f"Unknown operation '{op}'")


BINARY = {"add", "sub", "mul", "div", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}
history = []
errors = 0


def main():
    global errors
    print("Operations:", ", ".join(sorted(BINARY | UNARY)), "| type 'quit' to exit")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        status = "OK"
        try:
            if op not in BINARY | UNARY:
                raise ValueError(f"Unknown operation '{op}'")
            a = float(input("First number: "))
            b = float(input("Second number: ")) if op in BINARY else None
            result = calculate(op, a, b)
        except ZeroDivisionError:
            errors += 1
            status = "ZeroDivisionError"
            print("Error: division by zero is not allowed.")
        except OverflowError:
            errors += 1
            status = "OverflowError"
            print("Error: result is too large.")
        except (NegativeSqrtError, NonPositiveLogError) as e:
            errors += 1
            status = type(e).__name__
            print("Error:", e)
        except ValueError as e:
            errors += 1
            status = "ValueError"
            print("Error: invalid input -", e)
        else:
            print(f"Result: {result}")
            history.append({"op": op, "a": a, "b": b, "result": result})
        finally:
            print(f"[AUDIT] status={status} | valid calcs={len(history)} | errors={errors}")

    print("\n===== CALCULATION HISTORY =====")
    for i, h in enumerate(history, 1):
        args = f"{h['a']}" if h["b"] is None else f"{h['a']}, {h['b']}"
        print(f"{i}. {h['op']}({args}) = {h['result']}")


if __name__ == "__main__":
    main()
