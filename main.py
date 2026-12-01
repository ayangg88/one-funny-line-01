# SPDX-License-Identifier: MIT
"""One funny line for the make.fun One Funny Line bounty.

Writes a single joke to /output/entry.txt: a meditation app that
treats mindfulness like a performance review.
"""

LINE = "I installed a meditation app; it now sends me push notifications that say 'breathe' in the tone of a disappointed manager."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
