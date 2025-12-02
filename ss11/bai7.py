import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns  # chỉ dùng seaborn cho heatmap

# Tạo ma trận ngẫu nhiên 10x10
matrix = np.random.rand(10, 10)

plt.figure(figsize=(8, 6))
sns.heatmap(matrix, cmap="viridis", annot=False)

plt.title("Heatmap ma trận 10x10")
plt.xlabel("Cột")
plt.ylabel("Hàng")
plt.show()
