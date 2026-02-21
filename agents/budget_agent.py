from graph import TravelState


def budget_agent(state: TravelState) -> TravelState:

    days = state.get("days")
    budget = state.get("budget")

    if not days or not budget:
        state["budget_summary"] = None
        state["budget_status"] = None
        return state

    # Basic estimation logic (can improve later)
    stay_cost = days * 1200          # avg budget stay per night
    food_cost = days * 600           # avg daily food
    transport_cost = days * 1500     # mountain travel average
    misc_cost = days * 400           # entry fees, buffer

    total_estimated = stay_cost + food_cost + transport_cost + misc_cost

    state["budget_summary"] = {
        "stay": stay_cost,
        "food": food_cost,
        "transport": transport_cost,
        "misc": misc_cost,
        "total_estimated": total_estimated,
    }

    if total_estimated <= budget:
        state["budget_status"] = "Within Budget"
    else:
        state["budget_status"] = "Over Budget"

    return state
