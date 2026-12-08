import sys


def main() -> None:
    num_cases = int(sys.stdin.readline())

    for _ in range(num_cases):
        a, b, c = map(int, sys.stdin.readline().split())
        if a + b == c:
            print("+")
        else:
            print("-")


if __name__ == "__main__":
    main()

# solved
