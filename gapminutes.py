"""Find free windows in a same-day schedule."""
import argparse
import re


def minute(value: str) -> int:
    if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d|24:00", value, re.ASCII):
        raise argparse.ArgumentTypeError(f"invalid time: {value!r}; use HH:MM")
    hours, minutes = map(int, value.split(":"))
    return hours * 60 + minutes


def span(value: str) -> tuple[int, int]:
    try:
        start, end = map(minute, value.split("-"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("use HH:MM-HH:MM") from exc
    if start >= end:
        raise argparse.ArgumentTypeError("start must precede end on the same day")
    return start, end


def windows(bounds: tuple[int, int], blocks: list[tuple[int, int]],
            minimum: int = 1) -> list[tuple[int, int]]:
    """Subtract sorted, clipped busy blocks from a half-open time range."""
    cursor, end = bounds
    if minimum < 1 or not 0 <= cursor < end <= 1440:
        raise ValueError("invalid bounds or minimum")
    free = []
    for start, stop in sorted(blocks):
        if not 0 <= start < stop <= 1440:
            raise ValueError("invalid busy block")
        if stop <= cursor or start >= end:
            continue
        if start - cursor >= minimum:
            free.append((cursor, start))
        cursor = min(end, stop)
    if end - cursor >= minimum:
        free.append((cursor, end))
    return free


def clock(value: int) -> str:
    return f"{value // 60:02}:{value % 60:02}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--day", type=span, default="09:00-17:00")
    parser.add_argument("--busy", type=span, action="append", default=[])
    parser.add_argument("--min", type=int, default=1, help="minimum gap in minutes")
    args = parser.parse_args()
    if args.min < 1:
        parser.error("--min must be positive")
    for start, end in windows(args.day, args.busy, args.min):
        print(f"{clock(start)}-{clock(end)} ({end - start} min)")


if __name__ == "__main__":
    main()
