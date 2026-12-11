#!/usr/bin/env python3
"""Road Trip Planner - plan a drive: time, fuel, cost and rest stops.

Give total distance, average speed, fuel mileage and fuel price, or
use a built-in sample route. Offline, stdlib only.
"""
import argparse

ROUTES = {
    "delhi-jaipur": [("Delhi", "Jaipur", 280)],
    "delhi-agra-jaipur": [("Delhi", "Agra", 230), ("Agra", "Jaipur", 240)],
    "mumbai-goa": [("Mumbai", "Goa", 590)],
    "london-edinburgh": [("London", "Edinburgh", 650)],
    "la-las-vegas": [("Los Angeles", "Las Vegas", 435)],
}

def plan_legs(legs, speed, mileage, fuel_price):
    total_km = sum(d for _, _, d in legs)
    hours = total_km / speed
    fuel_litres = total_km / mileage
    cost = fuel_litres * fuel_price
    stops = int(total_km // 250)  # rest stop every ~250 km
    return total_km, hours, fuel_litres, cost, stops

def show(route_name, legs, speed, mileage, fuel_price):
    total_km, hours, fuel, cost, stops = plan_legs(legs, speed, mileage, fuel_price)
    print(f"Road trip - {route_name}")
    for a, b, d in legs:
        print(f"  {a} -> {b}: {d} km")
    print(f"  Total distance: {total_km} km ({total_km * 0.621371:,.0f} miles)")
    print(f"  Driving time:   {int(hours)} h {round((hours % 1) * 60)} min at {speed} km/h")
    print(f"  Fuel needed:    {fuel:.1f} litres ({mileage} km/l)")
    print(f"  Fuel cost:      ${cost:.2f} at ${fuel_price}/litre")
    print(f"  Rest stops:     {stops} (one every ~250 km)")

def main():
    p = argparse.ArgumentParser(description="Road Trip Planner")
    p.add_argument("--route", choices=sorted(ROUTES), help="Use a sample route")
    p.add_argument("--distance", type=float, help="Custom total distance in km")
    p.add_argument("--speed", type=float, default=70, help="Average speed km/h (default: 70)")
    p.add_argument("--mileage", type=float, default=15, help="Fuel mileage km/litre (default: 15)")
    p.add_argument("--fuel-price", type=float, default=1.10, help="Fuel price per litre in USD (default: 1.10)")
    args = p.parse_args()
    if args.route:
        show(args.route, ROUTES[args.route], args.speed, args.mileage, args.fuel_price)
        return
    if args.distance:
        if args.distance <= 0:
            raise SystemExit("Error: --distance must be positive.")
        show("custom trip", [("Start", "Destination", args.distance)],
             args.speed, args.mileage, args.fuel_price)
        return
    # Demo mode.
    print("Road Trip Planner - demo")
    show("delhi-agra-jaipur", ROUTES["delhi-agra-jaipur"], 70, 15, 1.10)
    print("\nTry: python3 road_trip_planner.py --route mumbai-goa")
    print("     python3 road_trip_planner.py --distance 500 --speed 80 --mileage 18")

if __name__ == "__main__":
    main()
