import json

#Load data from usa_city_data.json
with open("usa_city_data.json", "r") as f:
    usa_data = json.load(f)

def analyze_air_quality(components: dict) -> dict:
    """
    Evaluates air quality based on pollutant thresholds.
    Returns:
    {
        "status": "Good" | "Moderate" | "Bad",
        "issues": [ { "pollutant": "...", "value": X, "limit": Y, "excess": Z }, ... ]
    }
    """

    # Thresholds based roughly on WHO/EPA guidance
    limits = {
        "pm2_5": { "good": 12, "moderate": 35 },
        "pm10":  { "good": 54, "moderate": 80 },
        "no2":   { "good": 50, "moderate": 100 },
        "o3":    { "good": 100, "moderate": 120 },
        "co":    { "good": 5000, "moderate": 10000 },  # µg/m³ equivalent
        "so2":   { "good": 20, "moderate": 80 }
    }

    diagnostics = []
    worst_score = 1  # 1 good, 2 moderate, 3 bad

    for key, limit in limits.items():
        value = components.get(key)
        if value is None:
            continue

        if value > limit["moderate"]:
            worst_score = max(worst_score, 3)
            diagnostics.append({
                "pollutant": key,
                "value": value,
                "limit": limit["moderate"],
                "excess": round(value - limit["moderate"], 2),
                "severity": "High"
            })
        elif value > limit["good"]:
            worst_score = max(worst_score, 2)
            diagnostics.append({
                "pollutant": key,
                "value": value,
                "limit": limit["good"],
                "excess": round(value - limit["good"], 2),
                "severity": "Slightly elevated"
            })

    status = {1: "Good", 2: "Moderate", 3: "Bad"}[worst_score]

    return {
        "status": status,
        "issues": diagnostics
    }

for data in usa_data:
    city = data['city']
    #Get the air quality index if available
    components = data['list'][0]['components']
    air_quality = analyze_air_quality(components)
    print(f"City: {city}, Air Quality: {air_quality['status']}")

with open("india_city_data.json", "r") as f:
    india_data = json.load(f)
print("\n\n\n\n\n")

for data in india_data:
    city = data['city']
    #Get the air quality index if available
    components = data['list'][0]['components']
    air_quality = analyze_air_quality(components)
    print(f"City: {city}, Air Quality: {air_quality['status']}")
    