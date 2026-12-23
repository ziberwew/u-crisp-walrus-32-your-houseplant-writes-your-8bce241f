import os

# The plant files its appraisal: delegation, scored on the moisture meter.
LINE = (
    "Delegation: Needs improvement. My moisture meter has read 'DRY' "
    "since Monday. On Thursday he turned it to face me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
