"""Entry: one-line excuse after 'it works on my machine'."""

LINE = (
    "It works on my machine — the undocumented .env I never committed "
    "was doing the work, and the CEO watched it crash at 9:04."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
