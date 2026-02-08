from leap_year import is_leap_year


def test_leap_year_divisible_by_400():
    """Test years divisible by 400 are leap years."""
    assert is_leap_year(2000) is True
    assert is_leap_year(1600) is True


def test_leap_year_divisible_by_4_not_100():
    """Test years divisible by 4 but not 100 are leap years."""
    assert is_leap_year(2024) is True
    assert is_leap_year(2020) is True
    assert is_leap_year(2004) is True


def test_not_leap_year_divisible_by_100_not_400():
    """Test years divisible by 100 but not 400 are not leap years."""
    assert is_leap_year(1900) is False
    assert is_leap_year(1800) is False


def test_not_leap_year_not_divisible_by_4():
    """Test years not divisible by 4 are not leap years."""
    assert is_leap_year(2023) is False
    assert is_leap_year(2021) is False
    assert is_leap_year(2026) is False
