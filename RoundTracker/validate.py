def validate_round(strokes, num_holes=9):
    errors = []

    if len(strokes) != num_holes:
        errors.append(f"Expected {num_holes} holes, got {len(strokes)}")

    for hole, s in enumerate(strokes, start=1):
        if not isinstance(s, int) or s < 1 or s > 15:
            errors.append(f"Hole {hole}: invalid strokes ({s})")

    return errors