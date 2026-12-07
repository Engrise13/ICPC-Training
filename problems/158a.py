import sys


def main() -> None:
    _, k = map(int, sys.stdin.readline().split())
    scores = list(map(int, sys.stdin.readline().split()))
    threshold = scores[k - 1]

    passed = 0
    for score in scores:
        if score >= threshold and score > 0:
            passed += 1

    print(passed)


if __name__ == "__main__":
    main()

# solved
