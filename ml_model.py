def predict_gender(name):
    """
    Simple gender prediction based on name.
    This is a basic rule-based model for demonstration.
    For production, use ML models like gender_guesser or advanced models.
    """
    male_names = [
        "Rahul",
        "Rohan",
        "Amit",
        "Durga",
        "Prasad",
        "John",
        "Michael",
        "David",
        "James",
        "Robert",
        "Rajesh",
        "Arun",
        "Vikram",
        "Sanjay",
        "Arjun"
    ]
    female_names = [
        "Priya",
        "Anjali",
        "Sneha",
        "Pooja",
        "Neha",
        "Sarah",
        "Emma",
        "Mary",
        "Lisa",
        "Jennifer",
        "Kavya",
        "Divya",
        "Riya",
        "Meera",
        "Shreya"
    ]
    name_lower = name.lower()
    if name_lower in [n.lower() for n in male_names]:
        return "Male"
    elif name_lower in [n.lower() for n in female_names]:
        return "Female"
    return "Unknown"
