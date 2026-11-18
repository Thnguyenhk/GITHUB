import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. Khởi tạo đồ thị vô hướng cho mạng lưới GPS Navigation
G = nx.Graph()

nodes = {
    "Clinic": (0, 0),
    "Patient 1": (2, 3.5),
    "Patient 3": (4.2, 4.5),
    "Patient 2": (6.5, 2.0),  # Đích đến cuối cùng
}
for node, pos in nodes.items():
  G.add_node(node, pos=pos)

# Các tuyến đường và trọng số thời gian di chuyển (phút) thực tế giữa các nút
edges = [
    ("Clinic", "Patient 1", 15),
    ("Clinic", "Patient 3", 25),
    ("Patient 1", "Patient 3", 14),
    ("Patient 1", "Patient 2", 18),
    ("Patient 3", "Patient 2", 12),
]
for u, v, weight in edges:
  G.add_edge(u, v, weight=weight)

# 2. Sử dụng thuật toán Dijkstra để tìm đường đi ngắn nhất từ "Clinic" đến "Patient 2"
source_node = "Clinic"
target_node = "Patient 2"

best_path = nx.shortest_path(
    G, source=source_node, target=target_node, weight="weight"
)
min_cost = nx.shortest_path_length(
    G, source=source_node, target=target_node, weight="weight"
)

print(
    f"Dijkstra Shortest Path: {' -> '.join(best_path)} (Total Time:"
    f" {min_cost} mins)"
)

# 3. Vẽ giao diện đồ thị trực quan
fig, ax = plt.subplots(figsize=(10, 6))
pos = nx.get_node_attributes(G, "pos")

# Phân màu nút: Trạm y tế (Đỏ), Bệnh nhân đích (Cam đậm), Bệnh nhân trung gian (Xanh nhạt)
node_colors = []
for node in G.nodes():
  if node == "Clinic":
    node_colors.append("red")
  elif node == "Patient 2":
    node_colors.append("orange")
  else:
    node_colors.append("lightblue")

nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=3200, ax=ax)
nx.draw_networkx_labels(
    G,
    pos,
    font_size=11,
    font_weight="bold",
    font_family="sans-serif",
    ax=ax,
    font_color="black",
)

# Vẽ toàn bộ mạng lưới đường đi nền (nét đứt xám nhạt)
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=G.edges(),
    edge_color="#d0d0d0",
    width=1.5,
    style="dashed",
    ax=ax,
)

# Hiển thị nhãn thời gian di chuyển trên các cạnh
edge_labels = {(u, v): f"{d['weight']}m" for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    font_size=9,
    font_weight="bold",
    label_pos=0.5,
    ax=ax,
)

# Tô đậm lộ trình tối ưu của Dijkstra bằng màu xanh lá
optimal_edges = list(zip(best_path[:-1], best_path[1:]))
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=optimal_edges,
    edge_color="green",
    width=4.0,
    ax=ax,
)

ax.set_title(
    f"Dijkstra GPS Navigation: {source_node} -> {target_node} (Total Time:"
    f" {min_cost} mins)",
    fontsize=13,
    fontweight="bold",
)
ax.axis("off")

# 4. Hiệu ứng động (Animation) chấm GPS di chuyển theo thuật toán Dijkstra
path_coords = [np.array(pos[node]) for node in best_path]

(nurse_dot,) = ax.plot(
    [],
    [],
    marker="o",
    color="darkorange",
    markersize=16,
    markeredgecolor="black",
    markeredgewidth=1.5,
    label="GPS Navigation (Dijkstra)",
)
plt.legend(loc="upper right")

frames_per_segment = 35
all_interpolated_coords = []
for i in range(len(path_coords) - 1):
  p1 = path_coords[i]
  p2 = path_coords[i + 1]
  x_steps = np.linspace(p1[0], p2[0], frames_per_segment)
  y_steps = np.linspace(p1[1], p2[1], frames_per_segment)
  for x, y in zip(x_steps, y_steps):
    all_interpolated_coords.append((x, y))


def init():
  nurse_dot.set_data([], [])
  return (nurse_dot,)


def update(frame):
  x, y = all_interpolated_coords[frame]
  nurse_dot.set_data([x], [y])
  return (nurse_dot,)


ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(all_interpolated_coords),
    init_func=init,
    interval=35,
    blit=True,
    repeat=True,
)

plt.tight_layout()
plt.show()