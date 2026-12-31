"""ForestLab Soil Health Assessor."""
from dataclasses import dataclass

@dataclass
class SoilSample:
    site: str
    ph: float
    organic_carbon_pct: float
    moisture_pct: float
    nitrogen_kg_ha: float
    phosphorus_kg_ha: float
    potassium_kg_ha: float

def score_range(value, low, ideal_low, ideal_high, high):
    if ideal_low <= value <= ideal_high:
        return 100.0
    if value < ideal_low:
        return max(0.0, 100 * (value - low) / (ideal_low - low)) if ideal_low > low else 0
    return max(0.0, 100 * (high - value) / (high - ideal_high)) if high > ideal_high else 0

def assess(sample):
    parts = {
        "pH": score_range(sample.ph, 3.5, 6.0, 7.5, 9.5),
        "Organic carbon": score_range(sample.organic_carbon_pct, 0, 1.5, 4, 8),
        "Moisture": score_range(sample.moisture_pct, 0, 20, 40, 80),
        "Nitrogen": score_range(sample.nitrogen_kg_ha, 0, 280, 560, 900),
        "Phosphorus": score_range(sample.phosphorus_kg_ha, 0, 25, 60, 120),
        "Potassium": score_range(sample.potassium_kg_ha, 0, 140, 330, 600),
    }
    weights = {"pH":0.2,"Organic carbon":0.25,"Moisture":0.15,"Nitrogen":0.15,"Phosphorus":0.12,"Potassium":0.13}
    total = sum(parts[k]*weights[k] for k in parts)
    return round(total,1), {k:round(v,1) for k,v in parts.items()}

def recommendations(sample):
    tips = []
    if sample.ph < 5.5: tips.append("Apply lime to raise pH")
    if sample.ph > 8.0: tips.append("Add gypsum / organic matter to lower alkalinity")
    if sample.organic_carbon_pct < 1.0: tips.append("Add compost and leaf mulch to build organic carbon")
    if sample.moisture_pct < 15: tips.append("Mulch and contour trenches to retain moisture")
    if sample.nitrogen_kg_ha < 200: tips.append("Plant leguminous cover crops for nitrogen")
    if sample.phosphorus_kg_ha < 15: tips.append("Apply rock phosphate")
    if sample.potassium_kg_ha < 110: tips.append("Add wood ash / potash source")
    return tips or ["Soil is balanced - maintain leaf litter cover"]

def grade(score):
    return "Excellent" if score>=80 else "Good" if score>=60 else "Fair" if score>=40 else "Poor - restoration needed"

def main():
    samples = [
        SoilSample("Primary forest floor",6.4,2.8,32,420,38,260),
        SoilSample("Degraded clearing",5.1,0.6,11,140,9,85),
        SoilSample("Riverbank plot",7.1,1.9,45,310,44,310),
        SoilSample("Alkaline patch",8.6,0.9,18,210,18,150),
    ]
    for s in samples:
        score, parts = assess(s)
        print(f"\n{s.site}: {score}/100 ({grade(score)})")
        print("  " + ", ".join(f"{k}={v}" for k,v in parts.items()))
        for tip in recommendations(s):
            print(f"  - {tip}")

if __name__ == "__main__":
    main()
