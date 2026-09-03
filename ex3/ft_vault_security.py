def secure_archive(file_name: str, action: str = "r",
                   content: str = "default") -> tuple[bool, str]:

    read_values = ('r', 0)
    write_values = ('w', 1)

    try:
        if action in read_values:
            with open(file_name, 'r') as archive:
                data = archive.read()
            return (True, data)

        elif action in write_values:
            with open(file_name, 'w') as archive:
                archive.write(content if content is not None else '')
            return (True, 'Content successfully written to file')

        else:
            return (False, "Error: 'action' must be "
                           "'r'/0 (read) or 'w'/1 (write)")

    except OSError as error:
        return (False, str(error))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file', 'r', 'hallo'))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('/etc/shadow', 'r', 'mm'))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive('archive_sample.txt'))
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    ok, previous_content = secure_archive('archive_sample.txt')
    if ok:
        print(secure_archive('archive_copy.txt', 'w', previous_content))
    else:
        print(f"Skipping write, read failed: {previous_content}")
