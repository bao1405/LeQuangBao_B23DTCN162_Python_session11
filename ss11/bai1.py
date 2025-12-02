import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 200)

# Hàm y = x^2 + 2x
y = x**2 + 2*x

plt.plot(x, y)

plt.title("Biểu đồ đầu tay của Ten")
plt.xlabel("Trục x")
plt.ylabel("Trục y")

plt.grid(True, linestyle="--")

plt.show()
