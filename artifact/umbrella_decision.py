#!/usr/bin/env python3
"""Should I bring an umbrella?

A short if/then/else program for upper primary (P5-P6) or Secondary 1
students. The core algorithm matches the CS Unplugged cards and the
Parsons problem in parsons-umbrella.html.

Use in class:
  1. Predict: if the answer is yes, what should the program print?
  2. Run the program twice: once with yes, once with no.
  3. Modify (extension): add a second condition, for example
     "if it is hot, wear a hat."

Any answer other than a recognised yes-value is treated as not raining.
That beginner limitation is intentional; see the teacher notes.
"""

from __future__ import annotations

YES_VALUES = {"yes", "y", "是", "下雨"}

BRING = "带上雨伞。Bring an umbrella."
LEAVE = "把伞留在家里。Leave the umbrella."


def advise_umbrella(raining: str) -> str:
    """Return umbrella advice for a yes/no weather answer.

    The decision is a single if/then/else:
        if it is raining, then bring an umbrella,
        else leave the umbrella at home.
    """
    answer = raining.strip().lower()
    if answer in YES_VALUES:
        return BRING
    else:
        return LEAVE


def main() -> None:
    raining = input("现在下雨吗？Is it raining? (yes/no): ")
    print(advise_umbrella(raining))

    # --- Use-Modify challenge (optional, for faster learners) ---
    # Ask a second question and add another if/else, for example:
    #
    # hot = input("天气很热吗？Is it hot? (yes/no): ")
    # if hot.strip().lower() in YES_VALUES:
    #     print("戴上帽子。Wear a hat.")
    # else:
    #     print("不用戴帽子。Leave the hat.")


if __name__ == "__main__":
    main()
