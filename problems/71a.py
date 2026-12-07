import sys


def main() -> None:
    num_lines = int(sys.stdin.readline())
    for i in range(num_lines):
        word = sys.stdin.readline().strip("\n")
        if len(word) > 10:
            print(f"{word[0]}{len(word) - 2}{word[-1]}")
        else:
            print(word)


if __name__ == "__main__":
    main()

# solved
