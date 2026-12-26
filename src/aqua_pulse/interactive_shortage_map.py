
from pathlib import Path

import pandas as pd
import folium
from folium.plugins import Fullscreen, MeasureControl

ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT / "data/processed/geospatial_shortage_analysis.csv"
OUTPUT_FILE = ROOT / "reports/maps/interactive_water_shortage_map.html"

CENTER = [20.2961, 85.8245]

# Load geospatial data
df = pd.read_csv(INPUT_FILE)

# Create output directory
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

# Assign risk categories
def get_risk_level(shortage):
    if shortage >= 70:
        return "High"
    elif shortage >= 50:
        return "Medium"
    return "Low"


def get_color(level):
    return {
        "High": "red",
        "Medium": "orange",
        "Low": "green"
    }[level]


df["risk_level"] = df["shortage_percentage"].apply(get_risk_level)

# Create interactive map
water_map = folium.Map(
    location=CENTER,
    zoom_start=12,
    tiles="OpenStreetMap"
)

# Add map controls
Fullscreen(position="topright").add_to(water_map)
MeasureControl(position="topleft").add_to(water_map)

# Create separate filter layers
risk_layers = {
    "High Risk": folium.FeatureGroup(name="High Risk Wards"),
    "Medium Risk": folium.FeatureGroup(name="Medium Risk Wards"),
    "Low Risk": folium.FeatureGroup(name="Low Risk Wards")
}

# Add ward markers
for _, row in df.iterrows():

    level = row["risk_level"]
    color = get_color(level)

    popup_html = f"""
    <div style="width:230px">
        <h4>{row['ward']}</h4>
        <b>Risk Level:</b> {level}<br>
        <b>Shortage:</b> {row['shortage_percentage']:.2f}%<br>
        <b>Shortage Records:</b> {row['shortage_records']}<br>
        <b>Average Supply Hours:</b> {row['average_supply_hours']:.2f}<br>
        <hr>
        <b>Coordinate Type:</b> Simulated
    </div>
    """

    marker = folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=9,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.75,
        weight=2,
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"{row['ward']} - {level} Risk"
    )

    if level == "High":
        marker.add_to(risk_layers["High Risk"])
    elif level == "Medium":
        marker.add_to(risk_layers["Medium Risk"])
    else:
        marker.add_to(risk_layers["Low Risk"])


# Add layers to map
for layer in risk_layers.values():
    layer.add_to(water_map)

# Add interactive layer control
folium.LayerControl(collapsed=False).add_to(water_map)

# Save map
water_map.save(str(OUTPUT_FILE))

# Summary
print("=" * 55)
print("AQUAPULSE AI - INTERACTIVE WATER SHORTAGE MAP")
print("=" * 55)

print("\nRISK DISTRIBUTION:")
print(df["risk_level"].value_counts())

print("\nTOTAL WARDS:", len(df))
print("HIGH RISK:", (df["risk_level"] == "High").sum())
print("MEDIUM RISK:", (df["risk_level"] == "Medium").sum())
print("LOW RISK:", (df["risk_level"] == "Low").sum())

print("\nMAP SAVED:")
print(OUTPUT_FILE)

print("\nNOTE: Ward coordinates are simulated, not official boundaries.")
print("=" * 55)
