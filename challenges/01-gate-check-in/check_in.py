def summarize_scans(scans: list[str], roster: set[str]) -> dict[str, int]:
    totals = {"admitted": 0, "duplicate": 0, "unknown": 0}
    for scan in scans:
        if scan in roster:
            totals["admitted"] += 1
        else:
            totals["unknown"] += 1
    return totals


def summarize_gates(batches: list[list[str]], roster: set[str]) -> list[dict[str, int]]:
    """Return one set of counters per batch, in upload order."""
    # Starter: each upload currently forgets what the previous gate admitted.
    return [summarize_scans(batch, roster) for batch in batches]
