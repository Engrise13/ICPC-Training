import sys


def main() -> None:
    w = int(sys.stdin.readline())
    if w % 2 == 0 and w != 2:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()

# solved
