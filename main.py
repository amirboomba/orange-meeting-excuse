from pathlib import Path


def build_excuse() -> str:
    # One crisp, sayable sentence (<=20 words) with an orange at the center of the disaster.
    return "I missed the meeting because an orange detonated in my bag, turning my notes into citrus evidence."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
