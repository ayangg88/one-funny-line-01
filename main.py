"""One Funny Line — a houseplant files a formal complaint.

The joke turns on escalation: a harmless hobby (talking to plants)
meets bureaucratic language (a filed noise complaint), and the fern —
the quietest plant in the room — is the one doing the filing.
"""

import os

LINE = "I started talking to my plants to help them grow, and now the fern has filed a noise complaint."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
