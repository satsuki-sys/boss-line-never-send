"""One line to your boss you'd never send.

The exact moment: the '??' ping four minutes after the task was assigned,
followed by 'any update?' during the screen-share of the work itself.
Typed, stared at, deleted — every single time.
"""

import os

# The unsent reply, sharpened after a re-read: the boss isn't managing,
# he's hitting F5 on a person and wondering why the page won't load
# faster. The screen-share detail is the exact moment that sells it —
# the update he asked for was already on his screen.
ENTRY = (
    "You sent '??' four minutes after assigning it, then 'any update?' "
    "while I was screen-sharing myself doing it — I'm not slow, "
    "you're just refreshing a human like a webpage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
