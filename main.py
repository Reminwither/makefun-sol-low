import os
from pathlib import Path

PREDICTION = (
    "$57.85 — three straight lower lows and a thinning $58.50 bid: "
    "one more liquidation sweep tags the high-$57s within 24 hours, "
    "before any bounce worth trusting."
)


def main() -> None:
    """Write the prediction (180 characters max) to entry.txt without a trailing newline.

    Create the output directory if needed, using MAKEFUN_OUTPUT_DIR or /output.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
