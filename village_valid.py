def validate_village(CLOSING_TIME,OPENING_TIME,tractors,COST_PER_HOUR,breakdown_hours):

    if CLOSING_TIME <= OPENING_TIME:
        raise ValueError("Closing time must be after opening time")

    if not tractors:
        raise ValueError("At least one tractor is required")

    if COST_PER_HOUR < 0:
        raise ValueError("Operating cost cannot be negative")

    original_capacity = (CLOSING_TIME - OPENING_TIME) * len(tractors)

    if not 0 <= breakdown_hours <= original_capacity:
        raise ValueError("Invalid breakdown hours")


    breakdown_hours = 0

    for tractor in tractors:
        for hour in range(OPENING_TIME, CLOSING_TIME):
            if not tractor.is_available(hour):
                breakdown_hours += 1