"""Write one funny excuse for a cron job that ran every minute, not monthly."""

import os

LINE = (
    'Sorry — I read "once a month" as "once a minute, for a month," '
    "and 43,199 reruns later, grammar remains my weakest daemon."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 140 characters, one line.
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
