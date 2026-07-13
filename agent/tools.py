import os
import socket
from serpapi import GoogleSearch
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

load_dotenv()

def search_flights(origin: str, destination: str, date: str, return_date: str = None) -> dict:
    """Search Google Flights via SerpApi and return structured results."""

    socket.setdefaulttimeout(15)

    params = {
        "engine":        "google_flights",
        "departure_id":  origin,
        "arrival_id":    destination,
        "outbound_date": date,
        "currency":      "USD",
        "hl":            "en",
        "type":          "1" if return_date else "2",   # 1=one-way, 2=round-trip
        "api_key":       os.getenv("SERPAPI_KEY"),
    }
    if return_date:
        params["return_date"] = return_date

    try:
        search  = GoogleSearch(params)
        results = search.get_dict()

        # Catch SerpApi-level errors (returned as a key, not an exception)
        if "error" in results:
            return {"status": "error", "message": results["error"]}

        flights = results.get("best_flights", []) + results.get("other_flights", [])
        return {"status": "success", "flights": flights[:10]}

    except Exception as e:
        return {"status": "error", "message": str(e)}


def search_flights_parallel(searches: list) -> list:
    """
    searches: list of dicts, each with keys: origin, destination, date, return_date (optional)
    Runs all SerpApi calls simultaneously instead of one by one.
    """
    all_flights = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = {
            executor.submit(search_flights, **s): s for s in searches
        }
        for future in as_completed(futures, timeout=20):
            try:
                result = future.result()
                if result["status"] == "success":
                    all_flights.extend(result["flights"])
                else:
                    print(f"  [tool error] {result.get('message')}")
            except Exception as e:
                print(f"  [parallel search error] {e}")
    return all_flights


def compare_and_rank(flights: list) -> list:
    """Sort flights by price, then by total duration."""
    return sorted(flights, key=lambda x: (x.get('price', 9999), x.get('total_duration', 9999)))


