#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Prints one short alarm-clock text: funny on the surface, but with
enough of a sting to get feet on the floor instead of a snooze.
"""


def alarm_text() -> str:
    """Return the alarm message, exactly as it should be read at 5 a.m."""
    lines = [
        "5:00 A.M. Feet on the floor.",
        "'Five more minutes' is how yesterday-you keeps robbing today-you,",
        "and the snooze button is his accomplice. Nobody is coming to save",
        "you - but coffee is, and it is already disappointed in you.",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print(alarm_text())
