"""Print a self-incriminating bug-report subject line.

Drafts considered, in order:
1. Password typed into the username box so support could see it.
   Clear self-own, but password jokes are a crowded field.
2. Fitness tracker left on the cat, reporting a heroic nap.
   Concrete and general, though pet-tracker jokes feel familiar.
3. Falling asleep rewinding an audiobook to where I fell asleep.
   A neat loop, but the app still sounds like the one at fault.
4. A shopping list deleted after its owner wrote an instruction
   on it that the app simply obeyed. Fresh, one breath, and the
   reporter's blunder is the whole joke.
"""

# Revision: "a note to myself" lands the turn on the last words and
# makes it unmistakable the instruction was never meant for the app,
# which obeyed it anyway. Nineteen words, one breath, no tech jargon.
LINE = (
    "App deleted my shopping list because I wrote "
    "'delete this list' at the bottom as a note to myself."
)


def main() -> None:
    print(LINE)
    try:
        from pathlib import Path

        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
