import os
from pathlib import Path

ENTRY = "I dropped your call to prioritize your smart fridge: it urgently needed to confirm it\'s still cold."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if out_dir:
        candidates.append(Path(out_dir) / "entry.txt")
    candidates.append(Path("output") / "entry.txt")
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()
