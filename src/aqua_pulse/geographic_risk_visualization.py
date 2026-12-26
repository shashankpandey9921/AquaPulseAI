from pathlib import Path
import pandas as pd
import folium
from folium.plugins import HeatMap

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data" / "processed"
OUTPUT_DIR = ROOT / "reports" / "maps"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(
    DATA_DIR / "geospatial_shortage_analysis.csv"
)

# Create geographic risk map
m = folium.Map(
    location=[20.2961, 85.8245],
    zoom_start=12,
    tiles="CartoDB positron"
)

# Risk categories
def get_risk(value):
    if value >= 70:
        return "High"
    elif value >= 50:
        return "Medium"
    else:
        return "Low"

def get_color(risk):
    colors = {
        "High": "red",
        "Medium": "orange",
        "Low": "green"
    }
    return colors[risk]

df["geographic_risk"] = df["shortage_percentage"].apply(get_risk)

# Add ward markers
for _, row in df.iterrows():

    risk = row["geographic_risk"]
    color = get_color(risk)

    popup = f"""
    <b>{row['ward']}</b><br>
    Risk Level: {risk}<br>
    Shortage: {row['shortage_percentage']}%<br>
    Average Demand: {row['average_demand']}<br>
    Average Available: {row['average_available']}<br>
    Coordinates: Simulated
    """

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=7 + row["shortage_percentage"] / 20,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.75,
        popup=folium.Popup(popup, max_width=300),
        tooltip=f"{row['ward']} - {risk} Risk"
    ).add_to(m)

# Add shortage intensity heatmap
heat_data = [
    [row["latitude"], row["longitude"], row["shortage_percentage"]]
    for _, row in df.iterrows()
]

HeatMap(
    heat_data,
    radius=25,
    blur=20,
    min_opacity=0.4
).add_to(m)

# Add legend
legend_html = """
<div style="
position: fixed;
bottom: 30px;
left: 30px;
width: 180px;
background-color: white;
border: 2px solid grey;
z-index: 9999;
padding: 10px;
font-size: 14px;
">
<b>Water Shortage Risk</b><br>
<span style="color:red;">●</span> High (70%+)<br>
<span style="color:orange;">●</span> Medium (50–69.99%)<br>
<span style="color:green;">●</span> Low (<50%)<br>
</div>
"""

m.get_root().html.add_child(
    folium.Element(legend_html)
)

# Save map
output_path = OUTPUT_DIR / "geographic_risk_map.html"
m.save(str(output_path))

print("=" * 60)
print("AQUAPULSE AI - GEOGRAPHIC RISK VISUALIZATION")
print("=" * 60)

print("\nGEOGRAPHIC RISK DISTRIBUTION:")
print(df["geographic_risk"].value_counts())

print("\nAVERAGE SHORTAGE PERCENTAGE:")
print(round(df["shortage_percentage"].mean(), 2), "%")

print("\nTOTAL LOCATIONS:", len(df))

print("\nMap saved:", output_path)
print("\nGEOGRAPHIC RISK VISUALIZATION COMPLETED")