from pathlib import Path
from shutil import copyfile


def main():
    source = Path(__file__).resolve().with_name("cat.jpg")
    if not source.is_file():
        raise SystemExit(f"Error: cat.jpg not found at {source}. Place cat.jpg next to main.py.")

    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, target)
    print(f"Output: {target.resolve()} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
