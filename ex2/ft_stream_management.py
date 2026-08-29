import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        file = open(filename)
    except OSError as e:
        print(f"[STDERR] Error opening file '{filename}':"
              f" {e}", file=sys.stderr)
        return
    print("---")
    content = file.read()
    print(content)
    print("---")
    file.close()
    print(f"File '{filename}' closed.")

    print()
    print("Transform data:")
    print("---")
    transformed = "\n".join(line + "#" for line in content.splitlines())
    if content.endswith("\n"):
        transformed += "\n"
    print(transformed)
    print("---")

    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    new_filename = sys.stdin.readline().rstrip("\n")
    if new_filename == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    try:
        new_file = open(new_filename, "w")
        new_file.write(transformed)
        new_file.close()
    except OSError as e:
        print(f"[STDERR] Error opening file '{new_filename}':"
              f" {e}", file=sys.stderr)
        print("Data not saved.")
        return

    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
