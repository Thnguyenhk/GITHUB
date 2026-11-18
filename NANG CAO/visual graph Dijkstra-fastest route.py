import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. Khởi tạo đồ thị cho Member 4 (Fastest Route / Time)
G4 = nx.Graph()
nodes = {
    "Clinic": (0.0, 0.0),
    "Patient 1": (2.5, 4.0),
    "Patient 3": (5.5, 5.0),
    "Patient 2": (8.0, 2.5),
}
for node, pos in nodes.items():
  G4.add_node(node, pos=pos)

# Gán trọng số thời gian (phút), có kẹt xe nặng ở Clinic -> Patient 3 (25 phút)
edges_time = [
    ("Clinic", "Patient 1", 15),
    ("Clinic", "Patient 3", 25),  # Traffic jam!
    ("Patient 1", "Patient 3", 14),
    ("Patient 1", "Patient 2", 18),
    ("Patient 3", "Patient 2", 12),
]
for u, v, w in edges_time:
  G4.add_edge(u, v, weight=w)

# Chạy Dijkstra tìm đường nhanh nhất theo phút
path_time = nx.shortest_path(
    G4, source="Clinic", target="Patient 2", weight="weight"
)
time_min = nx.shortest_path_length(
    G4, source="Clinic", target="Patient 2", weight="weight"
)
print(
    f"[Member 4] Fastest Time Route: {' -> '.join(path_time)} (Total:"
    f" {time_min} mins)"
)

# 2. Vẽ biểu đồ trực quan
fig, ax = plt.subplots(figsize=(9, 6))
pos = nx.get_node_attributes(G4, "pos")

node_colors = [
    "red"
    if n == "Clinic"
    else ("orange" if n == "Patient 2" else "lightblue")
    for n in G4.nodes()
]
nx.draw_networkx_nodes(G4, pos, node_color=node_colors, node_size=3200, ax=ax)
nx.draw_networkx_labels(
    G4, pos, font_size=11, font_weight="bold", font_family="sans-serif", ax=ax
)

nx.draw_networkx_edges(
    G4,
    pos,
    edgelist=G4.edges(),
    edge_color="#c0c0c0",
    width=2.0,
    style="dashed",
    ax=ax,
)
edge_labels_time = {
    ("Clinic", "Patient 3"): "25m (Jam!)",
    ("Clinic", "Patient 1"): "15m",
    ("Patient 1", "Patient 3"): "14m",
    ("Patient 1", "Patient 2"): "18m",
    ("Patient 3", "Patient 2"): "12m",
}
nx.draw_networkx_edge_labels(
    G4, pos, edge_labels=edge_labels_time, font_size=10, font_weight="bold", ax=ax
)

optimal_edges_time = list(zip(path_time[:-1], path_time[1:]))
nx.draw_networkx_edges(
    G4, pos, edgelist=optimal_edges_time, edge_color="green", width=4.5, ax=ax
)

ax.set_title(
    f"Member 4: Fastest Route (Dijkstra's Algorithm with Traffic)\nRoute:"
    f" {' -> '.join(path_time)} (Total: {time_min} mins)",
    fontsize=12,
    fontweight="bold",
)
ax.axis("off")
ax.set_xlim(-1, 9)
ax.set_ylim(-1, 6)

# 3. Hiệu ứng động (Animation) chấm GPS di chuyển
path_coords_time = [np.array(pos[node]) for node in path_time]
(dot_time,) = ax.plot(
    [],
    [],
    marker="o",
    color="darkorange",
    markersize=16,
    markeredgecolor="black",
    markeredgewidth=1.5,
    label="GPS Tracker (Time)",
)
ax.legend(loc="upper left")

frames_per_segment = 40
coords_anim_time = []
for i in range(len(path_coords_time) - 1):
  p1 = path_coords_time[i]
  p2 = path_coords_time[i + 1]
  for x, y in zip(
      np.linspace(p1[0], p2[0], frames_per_segment),
      np.linspace(p1[1], p2[1], frames_per_segment),
  ):
    coords_anim_time.append((x, y))


def init():
  dot_time.set_data([], [])
  return (dot_time,)


def update(frame):
  x, y = coords_anim_time[frame]
  dot_time.set_data([x], [y])
  return (dot_time,)


ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(coords_anim_time),
    init_func=init,
    interval=35,
    blit=True,
    repeat=True,
)
plt.tight_layout()
plt.show()