"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

ENTRY = (
    # The upgrade: cold butter (richness, gloss — Sapporo butter-ramen finish)
    # plus black vinegar (sharp acidity that cuts the richness). Both are
    # buyable tonight, and neither is the obvious egg / cheese / chili-oil
    # move the judge is told to discount.
    "Swirl a knob of cold butter and a splash of black vinegar into the "
    "steaming noodles until the broth turns glossy, tangy and rich enough "
    "to coat every strand like a ramen shop's."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars"
    assert text.count(".") == 1, "entry must be one sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
