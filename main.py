"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Prints exactly one sentence: the umbrella's own excuse for breaking.

The line follows the winning one-liner shape: first-person object voice,
a huge specific number (4,812,693 counted raindrops), a short visceral
twist ("feel rain on its own skin"), and named concrete details (a
hailstorm named Kevin, a $6.99 CVS price tag).

Revision history:
- Draft: a generic "millions of raindrops" version with no named detail.
- Revision 1: counted the raindrops, named the hailstorm, added the
  price tag and shop to lower the umbrella's status for comic contrast.
- Revision 2: "wanted to feel the rain myself" became "also deserves to
  feel rain on its own skin", turning a whim into a rights claim and
  ending the sentence on the visceral image. "Snapped" was kept over
  "broke" because it doubles as the umbrella losing its temper.
"""

LINE = (
    "After 4,812,693 raindrops, two gales, and one hailstorm named Kevin, "
    "I snapped because a $6.99 CVS umbrella also deserves to feel rain "
    "on its own skin."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
