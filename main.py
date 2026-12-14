"""Post-incident report, filed by the incident."""

CONFIDENCE = 98
CALENDAR_AWARENESS = 100 - CONFIDENCE


def confession() -> str:
    return (
        "I force-pushed to main on Friday because my confidence was "
        f"{CONFIDENCE}% and my calendar awareness was, regrettably, "
        f"the other {CALENDAR_AWARENESS}%."
    )


if __name__ == "__main__":
    import pathlib

    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(confession() + "\n", encoding="utf-8")
