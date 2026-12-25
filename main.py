import os

EXCUSE = (
    "Sorry I'm late: the office printer held my badge hostage until "
    "I cleared its 47-page paper jam from 2019."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
