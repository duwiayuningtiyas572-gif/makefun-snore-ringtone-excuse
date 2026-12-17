import os

ENTRY = (
    "Sorry I'm two hours late, on my way: I bet Maya $50 I'd wake "
    "naturally; she recorded me, made my snore her ringtone. She won."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
