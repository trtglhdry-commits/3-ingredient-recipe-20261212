"""Write the 3-ingredient recipe line to /output/entry.txt."""

import os

LINE = (
    "400g halved mushrooms, 40g butter, 1 tbsp miso: sear dry, "
    "undisturbed 4 min till crusty, then baste in foaming miso butter "
    "\u2014 steakhouse umami, no steak."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
