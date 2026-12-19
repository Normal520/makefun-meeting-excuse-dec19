"""Write one funny excuse for missing a meeting to the output file."""

import os

LINE = "Sorry — I rehearsed the meeting alone, applauded myself, and assumed we'd already wrapped up."


def main():
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            print(LINE)
            return
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
