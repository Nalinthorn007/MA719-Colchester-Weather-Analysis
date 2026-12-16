def is_dry_day(precipitation_mm):
    """Return whether total precipitation is below 1.0 mm."""
    if precipitation_mm < 1.0:
        return True
    return False


def average_temperature(values):
    """Return the mean temperature, or None for an empty list."""
    if len(values) == 0:
        return None
    return sum(values) / len(values)


def count_dry_days(precipitation_values):
    """Count the days with less than 1.0 mm of total precipitation."""
    count = 0
    for amount in precipitation_values:
        if is_dry_day(amount):
            count += 1
    return count
