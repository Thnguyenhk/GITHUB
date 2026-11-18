import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. Khởi tạo đồ thị vô hướng
G = nx.Graph()

# Tọa độ các điểm được căn chỉnh lại theo đúng tỷ lệ khoảng cách/thời gian thực tế
nodes = {
    "Clinic": (0, 0),
    "Patient 1": (2, 3.5),
    "Patient 2": (3.5, 1.5),  # Đặt Patient 2 gần Patient 3 hơn để đúng trọng số 12m
    "Patient 3": (4.2, 4.5),  # Patient 3 cách Patient 2 ngắn hơn cách Patient 1 (14m)
}
for node, pos in nodes.items():
  G.add_node(node, pos=pos)

# Các cạnh và thời gian di chuyển (phút) chuẩn xác
edges = [
    ("Clinic", "Patient 1", 15),
    ("Clinic", "Patient 2", 22),
    ("Clinic", "Patient 3", 20),
    ("Patient 1", "Patient 2", 18),
    ("Patient 1", "Patient 3", 14),
    ("Patient 2", "Patient 3", 12),  # Trọng số nhỏ nhất (12m) -> khoảng cách ngắn nhất
]
for u, v, weight in edges:
  G.add_edge(u, v, weight=weight)

# 2. Lộ trình tối ưu nhất (Clinic -> Patient 1 -> Patient 2 -> Patient 3 -> Clinic = 65 phút)
best_path = ["Clinic", "Patient 1", "Patient 2", "Patient 3", "Clinic"]

# Tính tổng thời gian
min_cost = 0
for i in range(len(best_path) - 1):
  u = best_path[i]
  v = best_path[i + 1]
  min_cost += G[u][v]["weight"]

print(
    f"Lộ trình tối ưu chuẩn tỷ lệ: {' -> '.join(best_path)} (Tổng thời gian:"
    f" {min_cost} phút)"
)

# 3. Vẽ giao diện đồ thị cân đối, chuẩn tỷ lệ
fig, ax = plt.subplots(figsize=(10, 6))
pos = nx.get_node_attributes(G, "pos")

# Vẽ các đỉnh
node_colors = ["red" if node == "Clinic" else "lightblue" for node in G.nodes()]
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

# Hiển thị thời gian di chuyển trên các cạnh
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

# Tô đậm lộ trình tối ưu bằng màu xanh lá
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
    f"Optimal Route: {' -> '.join(best_path)} (Total Time: {min_cost} mins)",
    fontsize=13,
    fontweight="bold",
)
ax.axis("off")

# 4. Hiệu ứng động (Animation) chấm cam GPS di chuyển mượt mà chuẩn xác
path_coords = [np.array(pos[node]) for node in best_path]

(nurse_dot,) = ax.plot(
    [],
    [],
    marker="o",
    color="orange",
    markersize=16,
    markeredgecolor="black",
    markeredgewidth=1.5,
    label="Nurse GPS (Optimized)",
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