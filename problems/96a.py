import sys


def main() -> None:
    players = sys.stdin.readline().strip()
    if "1111111" in players or "0000000" in players:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()

# solved
