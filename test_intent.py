from graph import TravelState
from agents.intent_agent import intent_agent

state: TravelState = {
    "user_input": "Plan a 3 day trip to Badrinath under 8000 rupees",
    "destination": None,
    "days": None,
    "budget": None,
    "context": None,
    "final_answer": None
}

updated_state = intent_agent(state)

print(updated_state)
