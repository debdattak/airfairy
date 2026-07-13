import anthropic, json, os
from dotenv import load_dotenv
from agent.tools import search_flights, compare_and_rank
from agent.formatter import format_results

load_dotenv()
client = anthropic.Anthropic()

# Define tools Claude can call
TOOLS = [
    {
        "name": "search_flights",
        "description": "Search for flights between two airports on a given date.",
        "input_schema": {
            "type": "object",
            "properties": {
                "origin": {"type": "string", "description": "IATA airport code, e.g. LAX"},
                "destination": {"type": "string", "description": "IATA airport code, e.g. JFK"},
                "date": {"type": "string", "description": "Departure date YYYY-MM-DD"},
                "return_date": {"type": "string", "description": "Return date YYYY-MM-DD (optional)"}
            },
            "required": ["origin", "destination", "date"]
        }
    }
]

def run_agent(user_query: str) -> str:
    messages = [{"role": "user", "content": user_query}]
    all_flights = []

    # Agentic loop — Claude can call tools multiple times
    for _ in range(2):  # max 5 iterations
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=256,
            tools=TOOLS,
            system="You are a helpful flight deal finder. Extract origin, destination, and dates from the user query then call search_flights. IATA codes only for airports.",
            messages=messages,
        )

        if response.stop_reason == "end_turn":
            break

        if response.stop_reason == "tool_use":
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    result = search_flights(**block.input)
                    if result["status"] == "success":
                        all_flights.extend(result["flights"])
                    else:
                        print(f"  [tool error] {result.get('message', 'unknown error')}")
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": json.dumps(result)
                    })
            messages.append({"role": "assistant", "content": response.content})
            messages.append({"role": "user", "content": tool_results})

    ranked = compare_and_rank(all_flights)
    return format_results(ranked, user_query)