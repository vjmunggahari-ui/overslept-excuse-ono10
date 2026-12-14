import os

LINE = "I dreamed I showered, dressed and commuted — my brain marked me present and let my body clock out till 9:40."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Read-back self-check: exact content, single line, within limit.
    assert "\n" not in LINE and "\r" not in LINE
    assert len(LINE) <= 120
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
