# main.py
from agent.orchestrator import run_agent
print("\n✈  AI Airfare Deal Finder Agent")
print("Type your flight query below. Example:")
print("  Find cheapest flights from LAX to JFK on July 15th 2025")
while True:
    query = input("\nYour query (or type exit): ").strip()
    if query.lower() == "exit":
        print("Goodbye!"); break
    if query:
        print("\nSearching... please wait.\n")
        result = run_agent(query)
        print(result)