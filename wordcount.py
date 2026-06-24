import sys


def count_file(path):
    with open(path) as f:
        text = f.read()
    lines = text.splitlines()
    words = text.split()
    chars = len(text)
    print(path)
    print(f"  lines: {len(lines)}")
    print(f"  words: {len(words)}")
    print(f"  chars: {chars}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python wordcount.py <file>")
        sys.exit(1)
    count_file(sys.argv[1])
