import numpy as np
import matplotlib.pyplot as plt

# Tạo dữ liệu ngẫu nhiên từ 0 đến 50
x = np.random.randint(0, 51, 100)
y = np.random.randint(0, 51, 100)

# Vẽ biểu đồ scatter
plt.scatter(x, y)

# Tiêu đề và nhãn trục
plt.title("Biểu đồ Scatter của X và Y")
plt.xlabel("Trục X")
plt.ylabel("Trục Y")

plt.show()