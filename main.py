import os
import stat

RECIPE = """Iced Matcha Latte
3g ceremonial matcha · 50g water · 150g cold milk · 10g sugar · 100g ice
1. Sift matcha into a bowl, add sugar and 75°C water, whisk fast in W strokes until smooth with fine foam.
2. Add ice and milk to a glass; pour matcha slowly over the ice so it layers on top.
Tip: Above 80°C matcha turns bitter—75°C keeps it sweet and green.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
