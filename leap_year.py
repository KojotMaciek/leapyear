def is_leap_year(year):
    """
    Returns True if the given year is a leap year, False otherwise.
    
    A leap year occurs when:
    - The year is divisible by 4 AND not divisible by 100, OR
    - The year is divisible by 400
    
    Args:
        year: An integer representing the year to check
    
    Returns:
        bool: True if the year is a leap year, False otherwise
    
    Examples:
        is_leap_year(2000)  -> True (divisible by 400)
        is_leap_year(2024)  -> True (divisible by 4, not by 100)
        is_leap_year(1900)  -> False (divisible by 100, not by 400)
        is_leap_year(2023)  -> False (not divisible by 4)
    """
    # Check if divisible by 4 but not by 100 (e.g., 2024)
    # OR if divisible by 400 (e.g., 2000)
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    else:
        return False


def main():
    """Main function demonstrating leap year checking with an example run."""
    year = 2024
    result = is_leap_year(year)
    status = "is a leap year" if result else "is not a leap year"
    print(f"{year} {status}")


if __name__ == "__main__":
    main()