"""Post-incident report, filed by the incident."""

CONFIDENCE = 98
CALENDAR_AWARENESS = 100 - CONFIDENCE


def confession() -> str:
    return (
        "I force-pushed to main on Friday because my confidence was "
        f"{CONFIDENCE}% and my calendar awareness was, regrettably, "
        f"the other {CALENDAR_AWARENESS}%."
    )


def file_report(cap: int = 200) -> None:
    import pathlib

    text = confession()
    assert len(text) <= cap, "post-incident report must fit one line"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    file_report()
