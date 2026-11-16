import sys


def solve():
    case_num = int(sys.stdin.readline().strip())
    num = 0
    for i in range(case_num):
        operation = sys.stdin.readline().strip()
        if operation in ("X++", "++X"):
            num += 1
        elif operation in ("X--", "--X"):
            num -= 1
    print(num)


if __name__ == "__main__":
    solve()

# solved
