import os

ENTRY = "When the Wi-Fi dies, I will move into an IKEA display living room at 10:30 with my laptop and 14 meatballs, pretend to test a sofa called Blorpf for six hours, and hold meetings by its fake fireplace until security adopts me."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
