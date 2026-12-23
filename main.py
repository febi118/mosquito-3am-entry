import os

LINE = "3:12 a.m. Pillow's cold side, then your left eyelid. You blinked — I took it as applause."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
