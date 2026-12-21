import os

LINE = (
    "Electric bill hit $212 because every light was on at noon, "
    "so your bathroom bulbs are in the junk drawer and your sister had to shower by candlelight."
)
assert 1 <= len(LINE) <= 160


def main():
    targets = ["/output/entry.txt", "entry.txt"]
    for target in targets:
        try:
            folder = os.path.dirname(target)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE)
            os.chmod(target, 0o644)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
