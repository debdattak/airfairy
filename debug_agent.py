"""
debug_agent.py — Run this from inside your airfare-agent/ folder.
It tests each component independently so you can see exactly where things break.
"""

import os, json
from dotenv import load_dotenv

load_dotenv()

# ─── 1. Check API keys are loaded ────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 1: Checking API keys")
print("="*60)

anthropic_key = os.getenv("ANTHROPIC_API_KEY")
serpapi_key   = os.getenv("SERPAPI_KEY")

print(f"  ANTHROPIC_API_KEY: {'✅ Found (' + anthropic_key[:12] + '...)' if anthropic_key else '❌ MISSING — check .env file'}")
print(f"  SERPAPI_KEY:       {'✅ Found (' + serpapi_key[:8] + '...)' if serpapi_key else '❌ MISSING — check .env file'}")

if not anthropic_key or not serpapi_key:
    print("\n❌ Fix the missing keys in your .env file before continuing.")
    exit(1)

# ─── 2. Raw SerpApi call ──────────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 2: Raw SerpApi Google Flights call (LAX → JFK, 2026-08-01)")
print("="*60)

try:
    from serpapi import GoogleSearch

    params = {
        "engine":         "google_flights",
        "departure_id":   "LAX",
        "arrival_id":     "JFK",
        "outbound_date":  "2026-08-01",
        "currency":       "USD",
        "hl":             "en",
        "api_key":        serpapi_key,
    }

    search  = GoogleSearch(params)
    results = search.get_dict()

    # Show top-level keys so we know what came back
    print(f"\n  Top-level keys returned: {list(results.keys())}")

    # Check for errors from SerpApi itself
    if "error" in results:
        print(f"\n  ❌ SerpApi returned an error: {results['error']}")
    else:
        best   = results.get("best_flights",  [])
        other  = results.get("other_flights", [])
        print(f"\n  best_flights  → {len(best)} result(s)")
        print(f"  other_flights → {len(other)} result(s)")

        all_flights = best + other
        if all_flights:
            print(f"\n  ✅ Flights found! First result sample:")
            print(json.dumps(all_flights[0], indent=4))
        else:
            print("\n  ⚠  No flights in best_flights or other_flights.")
            print("  Showing full raw response so you can inspect it:\n")
            print(json.dumps(results, indent=2)[:3000])   # first 3000 chars

except ImportError:
    print("  ❌ 'serpapi' package not installed. Run:  pip install google-search-results")
except Exception as e:
    print(f"  ❌ Exception during SerpApi call: {type(e).__name__}: {e}")

# ─── 3. Test Anthropic tool-use call ─────────────────────────────────────────
print("\n" + "="*60)
print("STEP 3: Anthropic Claude — simple tool-use call")
print("="*60)

TOOLS = [
    {
        "name": "search_flights",
        "description": "Search for flights between two airports on a given date.",
        "input_schema": {
            "type": "object",
            "properties": {
                "origin":       {"type": "string", "description": "IATA airport code, e.g. LAX"},
                "destination":  {"type": "string", "description": "IATA airport code, e.g. JFK"},
                "date":         {"type": "string", "description": "Departure date YYYY-MM-DD"},
                "return_date":  {"type": "string", "description": "Return date YYYY-MM-DD (optional)"},
            },
            "required": ["origin", "destination", "date"],
        },
    }
]

try:
    import anthropic
    client = anthropic.Anthropic()

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        tools=TOOLS,
        system="You are a flight deal finder. Extract origin, destination, and date from the user query then call search_flights. Always use IATA airport codes.",
        messages=[{"role": "user", "content": "Find cheapest flights from LAX to CCU on July 16th 2026"}],
    )

    print(f"\n  stop_reason: {response.stop_reason}")
    print(f"  content blocks: {[b.type for b in response.content]}")

    for block in response.content:
        if block.type == "tool_use":
            print(f"\n  ✅ Claude called tool: {block.name}")
            print(f"     with input: {json.dumps(block.input, indent=6)}")
        elif block.type == "text":
            print(f"\n  Claude text response: {block.text}")

    if response.stop_reason != "tool_use":
        print("\n  ⚠  Claude did NOT call the tool. It returned a plain text response instead.")
        print("  This usually means Claude couldn't extract a valid date/airport from the query.")

except Exception as e:
    print(f"  ❌ Exception during Anthropic call: {type(e).__name__}: {e}")

# ─── 4. CCU-specific check ───────────────────────────────────────────────────
print("\n" + "="*60)
print("STEP 4: SerpApi call with CCU (Kolkata) specifically")
print("="*60)

try:
    from serpapi import GoogleSearch

    params = {
        "engine":        "google_flights",
        "departure_id":  "LAX",
        "arrival_id":    "CCU",
        "outbound_date": "2026-07-16",
        "currency":      "USD",
        "hl":            "en",
        "api_key":       serpapi_key,
    }

    search  = GoogleSearch(params)
    results = search.get_dict()

    if "error" in results:
        print(f"\n  ❌ SerpApi error for LAX→CCU: {results['error']}")
    else:
        best  = results.get("best_flights",  [])
        other = results.get("other_flights", [])
        print(f"\n  best_flights  → {len(best)}")
        print(f"  other_flights → {len(other)}")
        if best or other:
            print("  ✅ Flights found for LAX→CCU!")
        else:
            print("  ⚠  No flights returned for LAX→CCU specifically.")
            print(f"  Top-level keys: {list(results.keys())}")

except Exception as e:
    print(f"  ❌ Exception: {type(e).__name__}: {e}")

print("\n" + "="*60)
print("Diagnostics complete. Share the output above to get targeted help.")
print("="*60 + "\n")