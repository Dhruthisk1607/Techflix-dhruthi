def get_optimized_path(congestion_level):
    # This is the core logic engine
    if congestion_level > 2:
        return "Route: 100ft Road (High Congestion) -> Rerouting to Old Madras Road (Clear)"
    else:
        return "Route: 100ft Road (Optimal)"

print("--- BENGALURU SMART MOBILITY ENGINE ---")
try:
    level = float(input("Enter Congestion Level (1.0 to 5.0): "))
    print("Calculating...")
    print(get_optimized_path(level))
except ValueError:
    print("Please enter a valid number.")