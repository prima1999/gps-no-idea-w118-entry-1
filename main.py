"""Write one GPS joke line to /output/entry.txt."""
import os


def main():
    line = "You have arrived at your destination. Unfortunately, your destination is a cornfield."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
