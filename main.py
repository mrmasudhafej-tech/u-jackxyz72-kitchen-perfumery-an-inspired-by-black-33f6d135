"""Write a beginner inspired-by Black Opium perfume recipe to /output/entry.txt."""

import os

ENTRY = """Black Opium-inspired perfume (about 35 ml, 30.0 g)
Weigh on a 0.1 g scale into a glass beaker:
24.0 g perfumer's alcohol (96% ethanol)
1.5 g vanillin crystals (vanilla)
1.0 g coffee absolute (black coffee)
0.8 g jasmine absolute
0.7 g orange blossom absolute
0.6 g pear accord fragrance oil
0.2 g pink pepper oil
0.6 g patchouli oil
0.6 g cedarwood oil
Fragrance 6.0 g (20%); batch 30.0 g.
Method: 1) Stir vanillin into alcohol until dissolved. 2) Stir in patchouli, cedarwood and coffee, then jasmine and orange blossom. 3) Add pear and pink pepper last; stir 1 minute. 4) Funnel into a dark spray bottle, cap and label with the date.
Macerate 2 weeks in a cool, dark cupboard, shaking gently daily for week 1, then cure 1 more week undisturbed (3 weeks total).
Safety: flammable-keep from flames, heat and children; avoid eyes/broken skin. Patch-test one spray on inner elbow, wait 24 hours; do not use if redness/itching appears. Follow suppliers' skin-use limits.
"""

# The gate allows 1..1000 characters. Fail loudly here rather than
# silently writing an entry that can never be judged.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
assert ENTRY.strip()


def output_path() -> str:
    """Grader path, with a local fallback for verification runs."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
