"""Write one wallet Yelp review to /output/entry.txt.

The review: a tired wallet rates its owner. The second star is for
the pocket-pat that checks the wallet is still there -- fond, and
something only a wallet would know. The other three stars are
buried under the evidence the wallet carries: expired coupons, a
$340 boot receipt kept since March, and a $12.99/month meditation
app opened once.
"""

import os

REVIEW = (
    "★★☆☆☆ Second star is for patting his pocket to check I'm "
    "here; the other three are buried under expired coupons, a "
    "$340 boot receipt from March, and a $12.99/month meditation "
    "app opened once."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    assert REVIEW.startswith("★★☆☆☆ ")
    # The rating is part of the joke: two stars given, three buried.
    assert REVIEW.count("★") == 2
    assert REVIEW.count("☆") == 3
    assert "$340" in REVIEW and "$12.99/month" in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
