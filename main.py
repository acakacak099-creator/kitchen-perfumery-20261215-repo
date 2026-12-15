"""Write the Kitchen Perfumery entry recipe to entry.txt."""

import os

ENTRY = (
    "Kitchen Belle, a 20 g inspired-by blend (public notes only). "
    "Weigh on a 0.01 g scale into a glass bottle: alcohol 16.00 g; "
    "blackcurrant absolute 0.30 g; pear accord 0.50 g; "
    "iris butter 0.40 g; jasmine absolute 0.60 g; "
    "orange blossom absolute 0.40 g; praline accord 0.70 g; "
    "vanilla absolute 0.50 g; patchouli oil 0.30 g; "
    "tonka bean absolute 0.30 g. Total 20.00 g. "
    "Add base first (praline, vanilla, patchouli, tonka), then heart "
    "(iris, jasmine, orange blossom), then top (blackcurrant, pear); "
    "pour in the alcohol last, cap, and roll gently for 1 minute. "
    "Rest in a dark cupboard 14 days, rolling once daily; on day 15 "
    "chill 2 hours, filter through a coffee filter into a spray bottle. "
    "Patch test: dab one drop inside your elbow, wait 24 hours, and "
    "skip wearing it if the skin reddens or itches."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
