import os
# A single name, written plainly to the requested file.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write("Persephone\n")


if __name__ == "__main__":
    main()
