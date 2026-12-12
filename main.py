import os

# Last words at 1%: the laptop speaks from its own fan, not from a stock joke.
LINE = (
    'Dying at 1%, it sighed: "My fan has been screaming since 2021. '
    'This is the first time you listened."'
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
