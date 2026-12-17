# Name: Rajeev Ranjan
# Roll Number: RU - 25 - 11103
# Unit: 2
# Question: 2.2

from functools import lru_cache

operations = 0


@lru_cache(None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n == 0 else n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    middle = len(values) // 2
    return values[middle] + recursive_sum(values[:middle]) + recursive_sum(values[middle + 1:])


def transform(values, discount=10):
    clean = list(filter(lambda x: x >= 0, values))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    print("Nonnegative:", clean, "Even:", evens)
    print("Discounted:", list(map(lambda x: round(x * (100 - discount) / 100, 2), evens)))
    print("Squared:", list(map(lambda x: x ** 2, evens)))


def main():
    global operations
    while True:
        choice = input("1 Fibonacci, 2 factorial, 3 list sum, 4 transform, 0 exit: ")
        if choice == "0":
            break
        try:
            if choice in ("1", "2"):
                n = int(input("Enter n (0-400): "))
                if not 0 <= n <= 400:
                    raise ValueError("Choose 0 to 400.")
                print([fibonacci(i) for i in range(n)] if choice == "1" else factorial(n))
            elif choice in ("3", "4"):
                values = list(map(int, input("Space-separated integers: ").split()))
                if choice == "3":
                    print(recursive_sum(values))
                else:
                    transform(values=values)
            else:
                print("Unknown option")
                continue
        except ValueError as error:
            print(error)
        else:
            operations += 1
            print("Completed operations:", operations)


if __name__ == "__main__":
    main()
