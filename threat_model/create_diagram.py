import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 13)
ax.set_ylim(0, 9)
ax.axis("off")

nodes = {
    "Internet": (5, 7.8),
    "Firewall": (5, 6.4),
    "Router": (5, 5.1),
    "Network Switch": (5, 3.8),
    "Employee Computers": (1.5, 2),
    "Internal Servers\nand Database": (4.2, 2),
    "Wireless Access\nPoint": (7, 2),
    "Security Monitoring": (10, 2),
    "VPN Gateway": (10, 6.4),
    "Cloud Applications\nand Storage": (10, 7.8),
}

for label, (x, y) in nodes.items():
    box = FancyBboxPatch(
        (x-1, y-0.35), 2, 0.7,
        boxstyle="round,pad=0.12",
        edgecolor="black",
        facecolor="lightblue",
        linewidth=1.5
    )
    ax.add_patch(box)
    ax.text(x, y, label, ha="center", va="center", fontsize=9)

def connect(a, b):
    x1, y1 = nodes[a]
    x2, y2 = nodes[b]
    ax.annotate("", xy=(x2, y2+0.4), xytext=(x1, y1-0.4),
                arrowprops=dict(arrowstyle="->", linewidth=1.5))

for a, b in [
    ("Internet", "Firewall"),
    ("Firewall", "Router"),
    ("Router", "Network Switch"),
    ("Network Switch", "Employee Computers"),
    ("Network Switch", "Internal Servers\nand Database"),
    ("Network Switch", "Wireless Access\nPoint"),
    ("Network Switch", "Security Monitoring"),
    ("Firewall", "VPN Gateway"),
    ("Internet", "Cloud Applications\nand Storage"),
]:
    connect(a, b)

plt.title("Small Organization Network Security Architecture",
          fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("threat_model/network_architecture.png", dpi=200)
plt.show()
