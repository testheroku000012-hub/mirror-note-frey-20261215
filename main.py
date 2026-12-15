"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, love — you rehearsed that argument to the shampoo bottle "
    "for 20 minutes; go win the real one, coffee's on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
