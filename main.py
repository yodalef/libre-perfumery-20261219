"""Emit a beginner kitchen-perfumery recipe inspired by Libre's notes."""

import os
from pathlib import Path

# One small 10 ml bottle, every material weighed in grams.
# Base notes go in first so the heavier absolutes dissolve evenly
# before the brighter top notes join them.
RECIPE = (
    "Libre-inspired kitchen blend, one 10 ml bottle (about 10 g total). "
    "Weigh on a 0.01 g scale into a glass vial. "
    "Top: lavender oil 0.60 g, mandarin oil 0.40 g, blackcurrant bud absolute 0.15 g, "
    "petitgrain oil 0.25 g. "
    "Heart: lavender absolute 0.50 g, orange blossom absolute 0.45 g, jasmine absolute 0.35 g. "
    "Base: white musk accord 0.40 g, vanilla absolute 0.30 g, cedarwood oil 0.25 g, "
    "ambergris accord 0.15 g. "
    "Add perfumer's alcohol 6.20 g. "
    "Mix base first, then heart, then top; swirl gently, pour in the alcohol, cap tight. "
    "Rest dark 14 days, shaking daily the first week. "
    "Chill overnight, coffee-filter if cloudy, decant to a spray bottle. "
    "Patch test: dab inside your elbow, wait 24 hours, skip if it itches or reddens; "
    "keep sprayed skin out of strong sun (citrus can mark it)."
)

CHAR_LIMIT = 800


def main() -> None:
    if not 1 <= len(RECIPE) <= CHAR_LIMIT:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, limit is {CHAR_LIMIT}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} characters")


if __name__ == "__main__":
    main()
