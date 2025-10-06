import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

n_stars = 200
stars = pd.DataFrame({
    "id": range(1, n_stars + 1),
    "name": [f"Star_{i}" for i in range(1, n_stars + 1)],
    "mass_solar_masses": np.random.uniform(0.1, 50, n_stars),
    "luminosity": np.random.uniform(0.01, 1000, n_stars),
    "temperature_K": np.random.uniform(2500, 30000, n_stars),
    "ra_deg": np.random.uniform(0, 360, n_stars),
    "dec_deg": np.random.uniform(-90, 90, n_stars),
    "distance_ly": np.random.uniform(1, 5000, n_stars)
})
stars.to_csv(f"{DATA_DIR}/stars.csv", index=False)
print("Created stars.csv")

n_galaxies = 50
galaxies = pd.DataFrame({
    "id": range(1, n_galaxies + 1),
    "name": [f"Galaxy_{i}" for i in range(1, n_galaxies + 1)],
    "type": np.random.choice(["Spiral", "Elliptical", "Irregular"], n_galaxies),
    "distance_mly": np.random.uniform(0.1, 10000, n_galaxies),
    "mass_billion_solar": np.random.uniform(1, 5000, n_galaxies),
})
galaxies.to_csv(f"{DATA_DIR}/galaxies.csv", index=False)
print("Created galaxies.csv")


n_research = 100
ai_research = pd.DataFrame({
    "id": range(1, n_research + 1),
    "year": np.random.randint(2010, 2025, n_research),
    "field": np.random.choice(["NLP", "CV", "RL", "AstroAI", "PhysicsML"], n_research),
    "papers": np.random.randint(10, 1000, n_research),
    "benchmarks": np.random.uniform(0.5, 0.99, n_research),
})
ai_research.to_csv(f"{DATA_DIR}/ai_research.csv", index=False)
print("Created ai_research.csv")

print("\nSummary:")
print(f"Stars: {len(stars)} rows | Galaxies: {len(galaxies)} rows | AI Research: {len(ai_research)} rows")

trend = ai_research.groupby("year")["benchmarks"].mean()
print("\nAI benchmark trend (mean by year):")
print(trend.round(3))

plt.figure(figsize=(10, 6))
plt.plot(trend.index, trend.values, marker='o', color='royalblue')
plt.title("AI Benchmark Score Trend (2010–2024)", fontsize=14, fontweight='bold')
plt.xlabel("Year")
plt.ylabel("Mean Benchmark Score")
plt.grid(True, alpha=0.4)
plt.tight_layout()
plt.show()

fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')

r = stars["distance_ly"]
ra_rad = np.deg2rad(stars["ra_deg"])
dec_rad = np.deg2rad(stars["dec_deg"])
x = r * np.cos(dec_rad) * np.cos(ra_rad)
y = r * np.cos(dec_rad) * np.sin(ra_rad)
z = r * np.sin(dec_rad)

p = ax.scatter(x, y, z, c=stars["temperature_K"], cmap="plasma", s=10)
fig.colorbar(p, ax=ax, label="Temperature (K)")
ax.set_title("3D Starfield Visualization")
ax.set_xlabel("X (ly)")
ax.set_ylabel("Y (ly)")
ax.set_zlabel("Z (ly)")
plt.show()
