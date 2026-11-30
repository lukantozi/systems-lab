import sys
import random

def main():
    if len(sys.argv) != 3:
        print("Usage: ./random-stream.py <unique> <total>")
        return 1

    try:
        uniq = int(sys.argv[1])
        total = int(sys.argv[2])
    except ValueError:
        print("Enter integers only")
        return 1

    nums = list(range(0, uniq))
    random.shuffle(nums)
    print(",".join(map(str, [random.choice(nums) for _ in range(total)])))

    return 0

if __name__ == "__main__":
    sys.exit(main())
