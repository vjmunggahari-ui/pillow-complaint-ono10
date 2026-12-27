import os

ENTRY = (
    "You cuddle me like a lover, drool on me like a baby, "
    "then kick me to the floor like an ex.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    line = written.rstrip("\n")
    assert "\n" not in line
    assert 1 <= len(line) <= 160


if __name__ == "__main__":
    main()
