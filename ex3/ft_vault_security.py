def secure_archive(file_name, action='r', content=None):
    """
    Safely access a file for reading or writing using a context manager.

    Parameters:
        file_name (str): mandatory, the name/path of the file to access.
        action (int or str): optional, indicates the action to perform.
            Accepted values: 'r' or 0 -> read (default)
                              'w' or 1 -> write
        content (str): optional, the content to write to the file
            (only used when action is a write action).

    Returns:
        tuple (bool, str):
            - bool: True if the operation succeeded, False otherwise.
            - str: the file's content on a successful read,
                   a success message on a successful write,
                   or an error message on failure.
    """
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
            return (False, "Error: 'action' must be 'r'/0 (read) or 'w'/1 (write)")

    except Exception as error:
        return (False, str(error))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive('/not/existing/file'))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive('/etc/master.passwd'))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive('archive_sample.txt'))
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    ok, previous_content = secure_archive('archive_sample.txt')
    print(secure_archive('archive_copy.txt', 'w', previous_content))
