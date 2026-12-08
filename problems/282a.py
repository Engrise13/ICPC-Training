import sys


def main() -> None:
    num_operations = int(sys.stdin.readline())
    x = 0

    for _ in range(num_operations):
        operation = sys.stdin.readline()
        if "+" in operation:
            x += 1
        else:
            x -= 1

    print(x)


if __name__ == "__main__":
    main()

# solved
