"""The Robots Moved In entry: one joke about robots in everyday life."""

import os

# Final line, with the doorbell given a specific bureaucratic twist.
ENTRY = (
    "The robots moved in quietly: now the vacuum judges my crumbs, the kettle "
    "withholds tea until I hydrate, and the doorbell asks guests to state "
    "their business in triplicate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
