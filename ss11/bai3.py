import numpy as np
import matplotlib.pyplot as plt

# Sinh dữ liệu ngẫu nhiên từ phân phối chuẩn
data = np.random.randn(1000)

# Vẽ histogram với 30 bins
plt.hist(data, bins=30)

# Tiêu đề và nhãn trục
plt.title("Histogram dữ liệu phân phối chuẩn")
plt.xlabel("Giá trị")
plt.ylabel("Tần suất")

plt.show()
