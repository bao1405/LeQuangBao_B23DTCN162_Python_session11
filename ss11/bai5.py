import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 200)

fig, axs = plt.subplots(2, 2, figsize=(10, 8))

# Cột 1 – lineplot
axs[0, 0].plot(x, x)
axs[0, 0].plot(x, x**2)
axs[0, 0].set_title("Lineplot: y = x và y = x²")

axs[1, 0].plot(x, x)
axs[1, 0].plot(x, x**2)
axs[1, 0].set_title("Lineplot (bản 2)")

# Cột 2 – scatter ngẫu nhiên
rand_x = np.random.rand(100)
rand_y = np.random.rand(100)
axs[0, 1].scatter(rand_x, rand_y)
axs[0, 1].set_title("Scatterplot 1")

rand_x2 = np.random.rand(100)
rand_y2 = np.random.rand(100)
axs[1, 1].scatter(rand_x2, rand_y2)
axs[1, 1].set_title("Scatterplot 2")

plt.tight_layout()
plt.show()