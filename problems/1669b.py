import sys
from collections import Counter


def main() -> None:
    num_cases = int(sys.stdin.readline())

    for _ in range(num_cases):
        sys.stdin.readline()
        counts = Counter(sys.stdin.readline().split())

        for number, count in counts.items():
            if count >= 3:
                print(number)
                break
        else:
            print(-1)


if __name__ == "__main__":
    main()

# solved
