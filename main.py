import os

ENTRY = "You punch me flat, drool through my best corner, drop your phone on my face at 2 a.m., then flip me to the cold side like I was hiding it from you."


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
