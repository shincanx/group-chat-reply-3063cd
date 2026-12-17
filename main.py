"""Write the single group-chat reply to the output directory."""

import os

# The reply: impose a cost nobody wants to pay, and the thread goes quiet.
LINE = "New rule: next reply is a four-minute voice note defending your side. No speeding up, no 'long story short.'"


def main():
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    open(out, "w", encoding="utf-8").write(LINE + "\n")


if __name__ == "__main__":
    main()
