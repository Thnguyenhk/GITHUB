import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. Khởi tạo đồ thị với tọa độ chuẩn
G = nx.Graph()
nodes = {
    "Clinic": (0.0, 0.0),
    "Patient 1": (2.5, 4.0),
    "Patient 3": (5.5, 5.0),
    "Patient 2": (8.0, 2.5),
}
for node, pos in nodes.items():
  G.add_node(node, pos=pos)
pos = nx.get_node_attributes(G, "pos")

# --- KỊCH BẢN 1: KHOẢNG CÁCH (KM) ---
edges_km = [
    ("Clinic", "Patient 1", 7),
    ("Clinic", "Patient 3", 8),
    ("Patient 1", "Patient 3", 4),
    ("Patient 1", "Patient 2", 9),
    ("Patient 3", "Patient 2", 5),
]
G_km = G.copy()
for u, v, w in edges_km:
  G_km.add_edge(u, v, weight=w)

path_km = nx.shortest_path(
    G_km, source="Clinic", target="Patient 2", weight="weight"
)
dist_km = nx.shortest_path_length(
    G_km, source="Clinic", target="Patient 2", weight="weight"
)

# --- KỊCH BẢN 2: THỜI GIAN + KẸT XE (MINUTES) ---
edges_time = [
    ("Clinic", "Patient 1", 15),
    ("Clinic", "Patient 3", 25),  # Kẹt xe
    ("Patient 1", "Patient 3", 14),
    ("Patient 1", "Patient 2", 18),
    ("Patient 3", "Patient 2", 12),
]
G_time = G.copy()
for u, v, w in edges_time:
  G_time.add_edge(u, v, weight=w)

path_time = nx.shortest_path(
    G_time, source="Clinic", target="Patient 2", weight="weight"
)
time_min = nx.shortest_path_length(
    G_time, source="Clinic", target="Patient 2", weight="weight"
)

# 2. Tạo cửa sổ gồm 2 biểu đồ song song
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# --- VẼ BIỂU ĐỒ 1 (KM) ---
node_colors_1 = [
    "red"
    if n == "Clinic"
    else ("orange" if n == "Patient 2" else "lightblue")
    for n in G_km.nodes()
]
nx.draw_networkx_nodes(
    G_km, pos, node_color=node_colors_1, node_size=2500, ax=ax1
)
nx.draw_networkx_labels(G_km, pos, font_size=10, font_weight="bold", ax=ax1)
nx.draw_networkx_edges(
    G_km,
    pos,
    edgelist=G_km.edges(),
    edge_color="#c0c0c0",
    width=1.5,
    style="dashed",
    ax=ax1,
)
edge_labels_km = {(u, v): f"{d['weight']} km" for u, v, d in G_km.edges(data=True)}
nx.draw_networkx_edge_labels(
    G_km, pos, edge_labels=edge_labels_km, font_size=9, ax=ax1
)
opt_edges_km = list(zip(path_km[:-1], path_km[1:]))
nx.draw_networkx_edges(
    G_km, pos, edgelist=opt_edges_km, edge_color="blue", width=3.5, ax=ax1
)
ax1.set_title(
    f"Goal 1: Shortest Distance\nRoute: {' -> '.join(path_km)} ({dist_km} km)",
    fontsize=11,
    fontweight="bold",
)
ax1.axis("off")
ax1.set_xlim(-1, 9)
ax1.set_ylim(-1, 6)

# --- VẼ BIỂU ĐỒ 2 (MINUTES + JAM) ---
node_colors_2 = [
    "red"
    if n == "Clinic"
    else ("orange" if n == "Patient 2" else "lightblue")
    for n in G_time.nodes()
]
nx.draw_networkx_nodes(
    G_time, pos, node_color=node_colors_2, node_size=2500, ax=ax2
)
nx.draw_networkx_labels(G_time, pos, font_size=10, font_weight="bold", ax=ax2)
nx.draw_networkx_edges(
    G_time,
    pos,
    edgelist=G_time.edges(),
    edge_color="#c0c0c0",
    width=1.5,
    style="dashed",
    ax=ax2,
)
edge_labels_time = {
    ("Clinic", "Patient 3"): "25m (Jam!)",
    ("Clinic", "Patient 1"): "15m",
    ("Patient 1", "Patient 3"): "14m",
    ("Patient 1", "Patient 2"): "18m",
    ("Patient 3", "Patient 2"): "12m",
}
nx.draw_networkx_edge_labels(
    G_time, pos, edge_labels=edge_labels_time, font_size=9, ax=ax2
)
opt_edges_time = list(zip(path_time[:-1], path_time[1:]))
nx.draw_networkx_edges(
    G_time, pos, edgelist=opt_edges_time, edge_color="green", width=3.5, ax=ax2
)
ax2.set_title(
    f"Goal 2: Fastest Time (With Traffic Jam)\nRoute:"
    f" {' -> '.join(path_time)} ({time_min} mins)",
    fontsize=11,
    fontweight="bold",
)
ax2.axis("off")
ax2.set_xlim(-1, 9)
ax2.set_ylim(-1, 6)

plt.suptitle(
    "GPS Navigation: Distance vs. Travel Time Comparison (Dijkstra's"
    " Algorithm)",
    fontsize=13,
    fontweight="bold",
)

# 3. Hiệu ứng động (Animation) cho cả 2 chấm GPS trên 2 biểu đồ
path_coords_km = [np.array(pos[node]) for node in path_km]
path_coords_time = [np.array(pos[node]) for node in path_time]

(dot_km,) = ax1.plot(
    [],
    [],
    marker="o",
    color="darkorange",
    markersize=14,
    markeredgecolor="black",
    label="GPS Tracker",
)
(dot_time,) = ax2.plot(
    [],
    [],
    marker="o",
    color="darkorange",
    markersize=14,
    markeredgecolor="black",
    label="GPS Tracker",
)
ax1.legend(loc="upper left")
ax2.legend(loc="upper left")

frames_per_segment = 40


def get_interpolated_coords(path_coords):
  coords = []
  for i in range(len(path_coords) - 1):
    p1 = path_coords[i]
    p2 = path_coords[i + 1]
    xs = np.linspace(p1[0], p2[0], frames_per_segment)
    ys = np.linspace(p1[1], p2[1], frames_per_segment)
    for x, y in zip(xs, ys):
      coords.append((x, y))
  return coords


coords_km_anim = get_interpolated_coords(path_coords_km)
coords_time_anim = get_interpolated_coords(path_coords_time)
max_frames = max(len(coords_km_anim), len(coords_time_anim))


def init():
  dot_km.set_data([], [])
  dot_time.set_data([], [])
  return dot_km, dot_time


def update(frame):
  # Lặp lại tọa độ nếu một bên ngắn hơn để animation chạy mượt
  idx_km = min(frame, len(coords_km_anim) - 1)
  idx_time = min(frame, len(coords_time_anim) - 1)

  xk, yk = coords_km_anim[idx_km]
  xt, yt = coords_time_anim[idx_time]

  dot_km.set_data([xk], [yk])
  dot_time.set_data([xt], [yt])
  return dot_km, dot_time


ani = animation.FuncAnimation(
    fig,
    update,
    frames=max_frames,
    init_func=init,
    interval=35,
    blit=True,
    repeat=True,
)

plt.tight_layout()
plt.show()