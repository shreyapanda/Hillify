from graph import TravelState
from agents.intent_agent import intent_agent
from agents.rag_agent import rag_agent

state: TravelState = {
    "user_input": "Plan a 3 day trip to Badrinath under 8000 rupees",
    "destination": None,
    "days": None,
    "budget": None,
    "context": None,
    "final_answer": None
}

state = intent_agent(state)
state = rag_agent(state)

print("\nUpdated State:\n")
print(state)
