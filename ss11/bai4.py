import numpy as np
import matplotlib.pyplot as plt

# Tạo dữ liệu
x = np.linspace(0, 10, 200)
y1 = x
y2 = x**2
y3 = x**3

# Vẽ ba đường với màu khác nhau
plt.plot(x, y1, label="y = x")
plt.plot(x, y2, label="y = x^2")
plt.plot(x, y3, label="y = x^3")

# Tiêu đề và nhãn trục
plt.title("So sánh các hàm số mũ")
plt.xlabel("Trục x")
plt.ylabel("Trục y")

# Hiển thị chú thích
plt.legend()

plt.show()
