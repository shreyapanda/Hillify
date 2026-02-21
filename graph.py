from typing import TypedDict, Optional


class TravelState(TypedDict):
    user_input: str
    destination: Optional[str]
    days: Optional[int]
    budget: Optional[int]
    context: Optional[str]
    final_answer: Optional[str]
