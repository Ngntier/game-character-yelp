"""Render one game character's Yelp review of the player controlling them."""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Review:
    """The pieces of a one-line review, kept apart until serving time."""

    stars: str
    reviewer: str
    grievance: str
    verdict: str


# An ancient dragon has standards, and pausing a death-duel for dairy
# while looting the hoard mid-chew falls some distance below them.
REVIEW = Review(
    stars="★☆☆☆☆",
    reviewer="Ancient dragon here:",
    grievance=(
        "he paused our death-duel to inhale 43 cheese wheels, looted my "
        "hoard mid-chew, and crouch-walked out for Sneak XP."
    ),
    verdict="Would not be slain again.",
)


def render(review: Review) -> str:
    """Stitch the review's pieces into its single published line."""
    return " ".join(
        (review.stars, review.reviewer, review.grievance, review.verdict)
    )


def main() -> None:
    """Write the rendered review to entry.txt in the output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(render(REVIEW) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
