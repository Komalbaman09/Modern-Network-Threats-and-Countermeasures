import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Scenario": ["Normal Traffic", "Simulated SYN Flood"],
    "SYN Packets": [20, 500],
    "SYN_ACK Packets": [19, 15],
    "ACK Packets": [19, 3],
}

df = pd.DataFrame(data)
df["Incomplete Handshakes"] = df["SYN Packets"] - df["ACK Packets"]
df["Incomplete Rate (%)"] = (
    df["Incomplete Handshakes"] / df["SYN Packets"] * 100
).round(2)

df.to_csv("datasets/syn_flood_simulation.csv", index=False)

print("\nTCP SYN Flood Simulation Results")
print(df.to_string(index=False))

ax = df.set_index("Scenario")[["SYN Packets", "ACK Packets"]].plot(
    kind="bar", figsize=(9, 5), rot=0
)
ax.set_title("Normal Traffic vs Simulated SYN Flood")
ax.set_ylabel("Number of Packets")
ax.set_xlabel("Scenario")
plt.tight_layout()
plt.savefig("attack_analysis/syn_flood_comparison.png", dpi=200)
plt.show()
