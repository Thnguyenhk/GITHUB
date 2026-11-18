import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. Khởi tạo đồ thị cho Member 3 (Shortest Distance)
G3 = nx.Graph()
nodes = {
    "Clinic": (0.0, 0.0),
    "Patient 1": (2.5, 4.0),
    "Patient 3": (5.5, 5.0),
    "Patient 2": (8.0, 2.5),
}
for node, pos in nodes.items():
  G3.add_node(node, pos=pos)

# Gán trọng số khoảng cách (km)
edges_km = [
    ("Clinic", "Patient 1", 7),
    ("Clinic", "Patient 3", 8),
    ("Patient 1", "Patient 3", 4),
    ("Patient 1", "Patient 2", 9),
    ("Patient 3", "Patient 2", 5),
]
for u, v, w in edges_km:
  G3.add_edge(u, v, weight=w)

# Chạy Dijkstra tìm đường ngắn nhất theo km
path_km = nx.shortest_path(
    G3, source="Clinic", target="Patient 2", weight="weight"
)
dist_km = nx.shortest_path_length(
    G3, source="Clinic", target="Patient 2", weight="weight"
)
print(
    f"[Member 3] Shortest Distance Route: {' -> '.join(path_km)} (Total:"
    f" {dist_km} km)"
)

# 2. Vẽ biểu đồ trực quan
fig, ax = plt.subplots(figsize=(9, 6))
pos = nx.get_node_attributes(G3, "pos")

node_colors = [
    "red"
    if n == "Clinic"
    else ("orange" if n == "Patient 2" else "lightblue")
    for n in G3.nodes()
]
nx.draw_networkx_nodes(G3, pos, node_color=node_colors, node_size=3200, ax=ax)
nx.draw_networkx_labels(
    G3, pos, font_size=11, font_weight="bold", font_family="sans-serif", ax=ax
)

nx.draw_networkx_edges(
    G3,
    pos,
    edgelist=G3.edges(),
    edge_color="#c0c0c0",
    width=2.0,
    style="dashed",
    ax=ax,
)
edge_labels_km = {(u, v): f"{d['weight']} km" for u, v, d in G3.edges(data=True)}
nx.draw_networkx_edge_labels(
    G3, pos, edge_labels=edge_labels_km, font_size=10, font_weight="bold", ax=ax
)

optimal_edges_km = list(zip(path_km[:-1], path_km[1:]))
nx.draw_networkx_edges(
    G3, pos, edgelist=optimal_edges_km, edge_color="blue", width=4.5, ax=ax
)

ax.set_title(
    f"Shortest Distance (Dijkstra's Algorithm)\nRoute:"
    f" {' -> '.join(path_km)} (Total: {dist_km} km)",
    fontsize=12,
    fontweight="bold",
)
ax.axis("off")
ax.set_xlim(-1, 9)
ax.set_ylim(-1, 6)

# 3. Hiệu ứng động (Animation) chấm GPS di chuyển
path_coords_km = [np.array(pos[node]) for node in path_km]
(dot_km,) = ax.plot(
    [],
    [],
    marker="o",
    color="darkorange",
    markersize=16,
    markeredgecolor="black",
    markeredgewidth=1.5,
    label="GPS Tracker (Distance)",
)
ax.legend(loc="upper left")

frames_per_segment = 40
coords_anim = []
for i in range(len(path_coords_km) - 1):
  p1 = path_coords_km[i]
  p2 = path_coords_km[i + 1]
  for x, y in zip(
      np.linspace(p1[0], p2[0], frames_per_segment),
      np.linspace(p1[1], p2[1], frames_per_segment),
  ):
    coords_anim.append((x, y))


def init():
  dot_km.set_data([], [])
  return (dot_km,)


def update(frame):
  x, y = coords_anim[frame]
  dot_km.set_data([x], [y])
  return (dot_km,)


ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(coords_anim),
    init_func=init,
    interval=35,
    blit=True,
    repeat=True,
)
plt.tight_layout()
plt.show()