def format_results(flights: list, query: str) -> str:
    if not flights:
        return "No flights found for your query."
    output = [f"\n✈  Top Flight Deals for: {query}\n" + "="*50]
    for i, f in enumerate(flights[:5], 1):
        legs = f.get("flights", [{}])
        airline = legs[0].get("airline", "Unknown") if legs else "Unknown"
        price = f.get("price", "N/A")
        duration = f.get("total_duration", 0)
        stops = len(legs) - 1
        stop_txt = "Nonstop" if stops == 0 else f"{stops} stop(s)"
        output.append(f"\n#{i}  {airline} — ${price}\n    Duration: {duration//60}h {duration%60}m | {stop_txt}")
    return "\n".join(output)