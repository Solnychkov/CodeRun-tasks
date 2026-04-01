def main():
    k = int(input())
    coords = [tuple(map(int, input().split())) for _ in range(k)]
    xs = [c[0] for c in coords]
    ys = [c[1] for c in coords]
    print(min(xs), min(ys), max(xs) + 1, max(ys) + 1)


if __name__ == "__main__":
    main()
