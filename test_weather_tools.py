from weather_tools import is_dry_day, average_temperature, count_dry_days


def test_no_precipitation_is_dry():
    assert is_dry_day(0.0)


def test_exactly_one_mm_is_not_dry():
    # test boundary: 1.0 mm counts as a wet day
    assert not is_dry_day(1.0)


def test_just_under_one_mm_is_dry():
    assert is_dry_day(0.9)


def test_average_of_two_temperatures():
    assert average_temperature([2, 4]) == 3


def test_average_temperature_empty_list_returns_none():
    # test edge case: no values -> no average (and no crash)
    assert average_temperature([]) is None


def test_count_dry_days():
    assert count_dry_days([0.0, 3.3, 1.0, 0.5]) == 2


def test_count_dry_days_empty_list():
    assert count_dry_days([]) == 0
