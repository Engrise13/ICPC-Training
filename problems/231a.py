import sys


def main() -> None:
    num_lines = int(sys.stdin.readline())
    solved_problems = 0

    for i in range(num_lines):
        votes = map(int, sys.stdin.readline().split())
        if sum(votes) >= 2:
            solved_problems += 1

    print(solved_problems)


if __name__ == "__main__":
    main()

# solved
