import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return
    filename = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        file = open(filename)
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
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

    new_filename = input("Enter new file name (or empty): ")
    if new_filename == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_filename}'")
    new_file = open(new_filename, "w")
    new_file.write(transformed)
    new_file.close()
    print(f"Data saved in file '{new_filename}'.")


if __name__ == "__main__":
    main()
