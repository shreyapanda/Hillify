from graph import TravelState
import re


def intent_agent(state: TravelState) -> TravelState:

    user_input = state["user_input"]
    user_input_lower = user_input.lower()

    # ---------------------------
    # Region Mapping
    # ---------------------------
    destinations_map = {
        "kumaun": ["Nainital", "Ranikhet", "Almora"],
        "garhwal": ["Badrinath", "Kedarnath", "Rishikesh", "Auli"]
    }

    # ---------------------------
    # Specific Destination List
    # ---------------------------
    specific_places = [
        "badrinath",
        "kedarnath",
        "rishikesh",
        "auli",
        "nainital",
        "ranikhet",
        "almora"
    ]

    found_destinations = []

    # Detect specific places
    for place in specific_places:
        if place in user_input_lower:
            found_destinations.append(place.capitalize())

    # If no specific place found → detect region
    if not found_destinations:
        if "kumaun" in user_input_lower:
            found_destinations.extend(destinations_map["kumaun"])
        elif "garhwal" in user_input_lower:
            found_destinations.extend(destinations_map["garhwal"])
        elif "char dham" in user_input_lower:
            found_destinations.extend(["Badrinath", "Kedarnath"])

    state["destination"] = found_destinations

    # ---------------------------
    # Extract Days
    # ---------------------------
    days_match = re.search(r'(\d+)\s*day', user_input_lower)
    state["days"] = int(days_match.group(1)) if days_match else None

    # ---------------------------
    # Extract Budget
    # ---------------------------
    budget_match = re.search(r'(\d+)', user_input_lower)
    state["budget"] = int(budget_match.group(1)) if budget_match else None

    # ---------------------------
    # Detect Preferences
    # ---------------------------
    preferences = []

    if "peace" in user_input_lower or "peaceful" in user_input_lower:
        preferences.append("peaceful")

    if "nature" in user_input_lower:
        preferences.append("nature")

    if "offbeat" in user_input_lower:
        preferences.append("offbeat")

    if "spiritual" in user_input_lower:
        preferences.append("spiritual")

    if "adventure" in user_input_lower:
        preferences.append("adventure")

    state["preferences"] = preferences

    return state
