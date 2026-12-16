"""Print one short, funny one-liner."""


def entry_line():
    return (
        "I told my alarm clock we needed space, "
        "so now it wakes me up from the other room at full volume."
    )


def main():
    line = entry_line()
    print(line)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
