from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import re

from rag_pipeline import retrieve_context
from agents.llm_agent import llm_agent
from travel_graph import ROUTE_GRAPH

app = FastAPI()

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Request Model
# -----------------------------
class TripRequest(BaseModel):
    query: str


# -----------------------------
# Utility Functions
# -----------------------------
def extract_days(query: str):
    match = re.search(r"\d+", query)
    if match:
        return int(match.group())
    return 2


def extract_destination(query: str):
    destinations = [
        "Rishikesh",
        "Auli",
        "Kedarnath",
        "Badrinath",
        "Nainital",
        "Almora",
        "Ranikhet"
    ]

    for place in destinations:
        if place.lower() in query.lower():
            return place

    return "Rishikesh"


def estimate_budget(days: int):
    return days * 3000


# -----------------------------
# Route Graph Logic
# -----------------------------
def get_route_places(destination: str):
    """
    Returns full logical route list including nearby places
    """
    if destination in ROUTE_GRAPH:
        route_data = ROUTE_GRAPH[destination]
        route_flow = route_data.get("route_flow", [])
        nearby = route_data.get("nearby", [])
        return route_flow + nearby

    return [destination]


# -----------------------------
# Main API Endpoint
# -----------------------------
@app.post("/plan-trip")
def plan_trip(request: TripRequest):

    query = request.query
    days = extract_days(query)
    destination = extract_destination(query)
    budget = estimate_budget(days)

    # 🔥 NEW: Route-aware retrieval
    route_places = get_route_places(destination)

    combined_context = ""

    for place in route_places:
        try:
            place_context = retrieve_context(query, place)
            combined_context += f"\n\nContext for {place}:\n{place_context}"
        except:
            continue

    # If no context found fallback to destination only
    if not combined_context:
        combined_context = retrieve_context(query, destination)

    state = {
        "user_input": query,
        "context": combined_context,
        "days": days,
        "budget": budget,
        "destination": destination,
        "route_flow": route_places,
        "final_answer": ""
    }

    result_state = llm_agent(state)

    return {
        "ai_generated_plan": result_state["final_answer"]
    }