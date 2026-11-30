# Seasons to general care advice; other seasons use a fallback.
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
}

# Plant types to care advice independently of the season.
PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}

# Suggest example plants by season.
PLANT_RECOMMENDATIONS = {
    "spring": "peas, lettuce, and pansies",
    "summer": "tomatoes, peppers, and zinnias",
    "autumn": "kale, spinach, and pansies",
    "winter": "kale, spinach, and pansies",
}


def generate_advice(season, plant_type):
    if season == "fall":
        season = "autumn"

    # Look up season and plant advice separately so either can use a fallback.
    season_advice = SEASON_ADVICE.get(season, "No advice for this season.")
    plant_advice = PLANT_ADVICE.get(
        plant_type, "No advice for this type of plant.")

    # Recommendations can exist even when a season has no general care advice.
    plants = PLANT_RECOMMENDATIONS.get(season)
    if plants is None:
        recommendation = "No plant recommendations for this season."
    else:
        recommendation = (
            f"Plants to consider for {season}: "
            f"{plants} (depending on your local climate)."
        )

    # Combine the two care messages and recommendation into separate lines.
    return f"{season_advice}\n{plant_advice}\n{recommendation}"


def main():
    # Normalize input before looking it up in the lowercase dictionary keys.
    season = input("Enter the season: ").strip().lower()
    plant_type = input("Enter the plant type: ").strip().lower()
    print(generate_advice(season, plant_type))


# Only prompt when run as a script, not when imported by another module.
if __name__ == "__main__":
    main()
