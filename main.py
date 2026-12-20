"""Out-of-office auto-reply entry."""


def main() -> None:
    entry = (
        "Out of office until Monday. I deleted the recurring standup series "
        "— all 214 of them. HR has emailed twice to ask if I quit. "
        "I have not replied."
    )
    print(entry)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
