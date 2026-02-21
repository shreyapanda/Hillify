from graph import TravelState
from agents.intent_agent import intent_agent
from agents.rag_agent import rag_agent
from agents.llm_agent import llm_agent
from agents.route_agent import route_agent
from agents.budget_agent import budget_agent


state: TravelState = {
    "user_input": "Plan 5 day Kumaun trip under 8000",
    "destination": None,
    "days": None,
    "budget": None,
    "context": None,
    "final_answer": None
}

state = intent_agent(state)
state = route_agent(state)
state = budget_agent(state)
state = rag_agent(state)
state = llm_agent(state)



print("\nFINAL OUTPUT:\n")
print(state["final_answer"])
