import sys


def solve():
    inp = sys.stdin.readline().strip()
    if "1111111" in inp or "0000000" in inp:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    solve()

# solved
