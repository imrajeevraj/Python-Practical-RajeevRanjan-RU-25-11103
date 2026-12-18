# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 2
# Question: 2.3

import math
import operator


class NegativeSqrtError(ValueError):
    pass


binary = {"+": operator.add, "-": operator.sub, "*": operator.mul,
          "/": operator.truediv, "^": math.pow}
unary = {"sqrt": math.sqrt, "log": math.log, "sin": math.sin,
         "cos": math.cos, "tan": math.tan}


def calculate(op, x, y=None):
    if op == "sqrt" and x < 0:
        raise NegativeSqrtError("Square root requires a nonnegative number.")
    if op in binary:
        result = binary[op](x, y)
    elif op in unary:
        result = unary[op](x)
    else:
        raise ValueError("Unknown operation")
    if not math.isfinite(result):
        raise OverflowError("Non-finite result")
    return result


def main():
    history = []
    print("Angles in radians. log uses base e.")
    while True:
        op = input("+ - * / ^ sqrt log sin cos tan history quit: ").strip()
        if op == "quit":
            break
        if op == "history":
            print(*history, sep="\n")
            continue
        status = "rejected"
        try:
            if op not in binary and op not in unary:
                raise ValueError("Unknown operation")
            x = float(input("x: "))
            y = float(input("y: ")) if op in binary else None
            result = calculate(op, x, y)
        except NegativeSqrtError as error:
            print(error)
        except ZeroDivisionError:
            print("Cannot divide by zero.")
        except OverflowError:
            print("Result outside numeric range.")
        except ValueError as error:
            print("Invalid input:", error)
        else:
            expression = f"{x} {op} {y}" if op in binary else f"{op}({x})"
            history.append(f"{expression} = {result}")
            print(history[-1])
            status = "saved"
        finally:
            print(f"Audit: {status} | Valid calculations: {len(history)}")


if __name__ == "__main__":
    main()
