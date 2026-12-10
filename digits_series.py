"""To make a series of digits."""

def slices(series: str, length: int) -> list[str]:
    """It includes exceptions."""
    if length == 0:
        raise ValueError("slice length cannot be zero")
    if length < 0:
        raise ValueError("slice length cannot be negative")
    if not series:
        raise ValueError("series cannot be empty")
    if length > len(series):
        raise ValueError("slice length cannot be greater than series length")

    return [series[item : item + length] for item in range(len(series) - length + 1)]