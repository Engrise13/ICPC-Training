import sys


def main() -> None:
    num_cases = int(sys.stdin.readline())

    for _ in range(num_cases):
        sys.stdin.readline()
        current_streak = 0
        longest_streak = 0

        for value in map(int, sys.stdin.readline().split()):
            if value == 0:
                current_streak += 1
                longest_streak = max(longest_streak, current_streak)
            else:
                current_streak = 0

        print(longest_streak)


if __name__ == "__main__":
    main()

# solved
