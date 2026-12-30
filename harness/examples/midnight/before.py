def daily_count(events, start, end):
    """Count the UTC events in a daily window."""
    return sum(start <= event <= end for event in events)
