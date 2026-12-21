"""Write the Good Girl inspired kitchen perfumery recipe to /output/entry.txt."""

import os

ENTRY = (
    "Good Girl, inspired by Carolina Herrera - a 50g kitchen batch at 18% strength. "
    "On a 0.1g scale weigh perfume-grade, skin-safe, alcohol-soluble fragrance "
    "materials (not kitchen extracts), each within its supplier's maximum use level: "
    "tuberose 2.2g, jasmine sambac 1.9g, coffee 1.4g, vanilla 1.2g, cacao 1.1g, "
    "tonka bean 0.8g, almond 0.4g, plus perfumer's alcohol 41.0g as carrier. "
    "A bright tuberose and jasmine sambac heart leads, coffee and cacao run through "
    "the middle, and a sweet almond, tonka bean and vanilla base sits underneath. "
    "Wearing gloves in a ventilated room, put the alcohol in a clean glass bottle, "
    "add the fragrance materials one at a time, and swirl until each dissolves. "
    "Cap and date it, macerate 4 weeks in a cool dark cupboard, shaking gently "
    "daily in week one, then filter into a spray bottle. Patch-test inside the "
    "elbow and wait 24 hours before wearing; stop if it itches or reddens. "
    "Flammable - keep from flames, eyes, broken skin and children, and never drink it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
