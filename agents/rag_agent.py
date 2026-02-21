from graph import TravelState
from rag_pipeline import retrieve_context

def rag_agent(state: TravelState) -> TravelState:

    query = state["user_input"]
    destinations = state["destination"]

    if not destinations:
        state["context"] = ""
        return state

    all_context = []

    for dest in destinations:
        context = retrieve_context(query, dest)
        all_context.append(context)

    state["context"] = "\n\n".join(all_context)

    return state
