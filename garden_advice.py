SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
}

PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}

PLANT_RECOMMENDATIONS = {
    "spring": "peas, lettuce, and pansies",
    "summer": "tomatoes, peppers, and zinnias",
    "autumn": "kale, spinach, and pansies",
    "winter": "kale, spinach, and pansies",
}


def generate_advice(season, plant_type):
    season_advice = SEASON_ADVICE.get(season, "No advice for this season.")
    plant_advice = PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")
    plants = PLANT_RECOMMENDATIONS.get(season)
    if plants is None:
        recommendation = "No plant recommendations for this season."
    else:
        recommendation = f"Plants to consider for {season}: {plants} (depending on your local climate)."
    return f"{season_advice}\n{plant_advice}\n{recommendation}"


def main():
    season = input("Enter the season: ").strip().lower()
    plant_type = input("Enter the plant type: ").strip().lower()
    print(generate_advice(season, plant_type))


if __name__ == "__main__":
    main()


# TODO: Add detailed comments explaining each block of code.
