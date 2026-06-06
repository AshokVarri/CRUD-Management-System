def predict_age_group(age: int) -> str:
    """A tiny example ML helper that maps age to a group."""
    if age < 13:
        return "Child"
    if age < 20:
        return "Teen"
    if age < 60:
        return "Adult"
    return "Senior"
