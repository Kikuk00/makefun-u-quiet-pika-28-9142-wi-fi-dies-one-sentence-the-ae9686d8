import os

ENTRY = "When the Wi-Fi dies, I will move rent-free into an IKEA display living room at 10:30 with my laptop and 14 meatballs, pretend to test a sofa called Blorpf for six hours, and hold meetings by its fake fireplace until security adopts me."


def validate(entry):
    if len(entry) > 240:
        raise ValueError(f"entry is {len(entry)} chars, over the 240-char gate")
    # One sentence: a single terminal period and no other sentence enders.
    if not entry.endswith(".") or sum(entry.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
