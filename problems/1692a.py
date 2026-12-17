import sys


def main() -> None:
    num_cases = int(sys.stdin.readline())

    for _ in range(num_cases):
        first_distance, *other_distances = map(int, sys.stdin.readline().split())
        ahead = 0
        for distance in other_distances:
            if distance > first_distance:
                ahead += 1
        print(ahead)


if __name__ == "__main__":
    main()

# solved
