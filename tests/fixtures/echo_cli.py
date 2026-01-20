import sys


def main() -> None:
    for line in sys.stdin:
        sys.stdout.write(f"echo: {line.strip()}\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
