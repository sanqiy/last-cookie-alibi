LINE = (
    "It was alone, going stale, and making eye contact. I did not eat "
    "the last cookie; I rescued it from loneliness."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
