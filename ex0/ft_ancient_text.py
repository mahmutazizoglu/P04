import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    filename = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        file = open(filename)
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    print("---")
    print(file.read())
    print("---")
    file.close()
    print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()
