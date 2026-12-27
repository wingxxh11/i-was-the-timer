import os


LINE = "One star: six minutes of burning pizza, four presses of my hush button, zero rescues. I wasn't dramatic — I was the timer."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("text must be a str")
    if "\n" in text or "\r" in text:
        raise ValueError("text must not contain newline or carriage return")
    if not (1 <= len(text) <= 180):
        raise ValueError("text length must be between 1 and 180 characters")
    if text.strip() == "":
        raise ValueError("text must not be whitespace-only")
    try:
        text.encode("utf-8")
    except (UnicodeEncodeError, UnicodeError):
        raise ValueError("text must be UTF-8 encodable")
    return text


def output_path():
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        test_file = "/output/.write_test"
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("")
        os.remove(test_file)
        return primary
    except (OSError, PermissionError, IOError):
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    text = validate(LINE)
    print(len(text))

    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    with open(path, "rb") as f:
        actual = f.read()
    expected = (text + "\n").encode("utf-8")
    if actual != expected:
        raise RuntimeError(f"file contents mismatch: {actual!r} != {expected!r}")


if __name__ == "__main__":
    main()
