def missing_sequences(received, start, end):
    """Return missing IDs in an inclusive window within one sequence epoch."""
    if not all(isinstance(value, int) and not isinstance(value, bool) for value in (start, end)):
        raise TypeError("window endpoints must be integers")
    start, end = int.__int__(start), int.__int__(end)
    if start > end:
        raise ValueError("start cannot exceed end")

    seen = set()
    for sequence_id in received:
        if not isinstance(sequence_id, int) or isinstance(sequence_id, bool):
            raise TypeError("sequence IDs must be integers")
        sequence_id = int.__int__(sequence_id)
        if start <= sequence_id <= end:
            seen.add(sequence_id)

    return [sequence_id for sequence_id in range(start, end + 1) if sequence_id not in seen]
