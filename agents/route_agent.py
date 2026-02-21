from graph import TravelState
from routes import ROUTE_MAP


def route_agent(state: TravelState) -> TravelState:

    destinations = state.get("destination", [])
    days = state.get("days")

    route_summary = []
    total_travel_time = 0

    # Estimate travel time between sequential destinations
    for i in range(len(destinations) - 1):
        pair = (destinations[i], destinations[i + 1])

        if pair in ROUTE_MAP:
            travel_time = ROUTE_MAP[pair]
            total_travel_time += travel_time
            route_summary.append(
                f"{destinations[i]} → {destinations[i+1]} : approx {travel_time} hours"
            )

    state["route_summary"] = route_summary
    state["estimated_travel_hours"] = total_travel_time

    # Warn if travel time too high for given days
    if days and total_travel_time > days * 6:
        state["route_warning"] = "Travel time may be high for given number of days."
    else:
        state["route_warning"] = None

    return state
