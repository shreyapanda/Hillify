import ollama
import re
from graph import TravelState


def llm_agent(state: TravelState) -> TravelState:

    query = state["user_input"]
    context = state["context"]
    days = state.get("days")
    budget = state.get("budget")
    destination = state.get("destination")

    if not context:
        state["final_answer"] = "Information not available in knowledge base."
        return state

    system_prompt = """
You are a strict Uttarakhand travel planner.

CRITICAL RULES:
1. Use ONLY the provided Relevant Context.
2. Respect the number of days EXACTLY.
3. Do NOT invent new destinations.
4. Follow realistic mountain travel logic.
"""

    prompt = f"""
USER REQUEST:
{query}

Days Allowed: {days}
Budget: {budget} INR
Destination: {destination}

Relevant Context:
{context}

Generate a realistic and structured itinerary.

STRICT FORMAT:

Region:
Overview:

Day 1:
Day 2:
...
(Generate exactly {days} days)

Budget Breakdown:
Travel Tips:
"""

    response = ollama.chat(
        model="mistral:latest",
        options={"temperature": 0.5},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )

    final_text = response["message"]["content"]

    # -----------------------------
    # 🔥 AUTO-FIX DAY COUNT
    # -----------------------------

    # Extract all day sections
    pattern = r"(Day\s+\d+.*?)(?=Day\s+\d+|$)"
    day_sections = re.findall(pattern, final_text, re.DOTALL)

    header_part = final_text.split("Day 1")[0] if "Day 1" in final_text else ""

    corrected_sections = []

    for section in day_sections:
        match = re.search(r"Day\s+(\d+)", section)
        if match:
            day_number = int(match.group(1))
            if day_number <= days:
                corrected_sections.append(section)

    # Rebuild corrected output
    if corrected_sections:
        final_output = header_part + "\n" + "\n".join(corrected_sections)
    else:
        final_output = final_text

    state["final_answer"] = final_output.strip()

    return state