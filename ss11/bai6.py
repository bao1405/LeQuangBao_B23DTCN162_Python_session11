import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 300)
y = np.sin(x)

plt.plot(x, y)

# Điểm cần chú thích
x_point = np.pi/2
y_point = np.sin(x_point)

plt.scatter([x_point], [y_point])
plt.annotate(
    "Điểm đặc biệt\nx = π/2",
    xy=(x_point, y_point),
    xytext=(x_point+0.5, y_point+0.5),
    arrowprops=dict(arrowstyle="->")
)

plt.title("Đồ thị y = sin(x)")
plt.xlabel("x")
plt.ylabel("sin(x)")
plt.show()
