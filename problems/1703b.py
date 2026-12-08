import sys


def main() -> None:
    num_cases = int(sys.stdin.readline())

    for _ in range(num_cases):
        sys.stdin.readline()
        solved = sys.stdin.readline().strip()
        print(len(solved) + len(set(solved)))


if __name__ == "__main__":
    main()

# solved
