from pathlib import Path

INGREDIENTS = "Scallops, browned butter, lemon"
METHOD = "sear 90 seconds a side in a ripping-hot pan, spoon the foaming butter over, and squeeze the lemon at the table."
ENTRY_TEXT = ": ".join((INGREDIENTS, METHOD))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
