from pathlib import Path
import pandas as pd
import folium

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "reports" / "maps"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    DATA_DIR / "geospatial_shortage_analysis.csv"
)

# Map centered on Bhubaneswar
m = folium.Map(
    location=[20.2961, 85.8245],
    zoom_start=12
)

def get_color(value):
    if value >= 70:
        return "red"
    elif value >= 50:
        return "orange"
    else:
        return "green"

# Add ward markers
for _, row in df.iterrows():

    color = get_color(row["shortage_percentage"])

    popup_text = f"""
    <b>{row['ward']}</b><br>
    Shortage: {row['shortage_percentage']}%<br>
    Shortage Records: {row['shortage_records']}<br>
    Average Supply Hours: {row['average_supply_hours']}<br>
    Coordinate Type: Simulated
    """

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=8,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.7,
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=row["ward"]
    ).add_to(m)

# Save map
output_path = OUTPUT_DIR / "ward_shortage_map.html"

m.save(str(output_path))

print("=" * 60)
print("AQUAPULSE AI - WARD SHORTAGE MAP")
print("=" * 60)

print("\nTotal wards mapped:", len(df))
print("High-risk wards:", (df["shortage_percentage"] >= 70).sum())
print("Moderate-risk wards:", (
    (df["shortage_percentage"] >= 50) &
    (df["shortage_percentage"] < 70)
).sum())
print("Low-risk wards:", (df["shortage_percentage"] < 50).sum())

print("\nMap saved:", output_path)
print("\nWARD SHORTAGE MAP COMPLETED")