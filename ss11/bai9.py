import numpy as np
import matplotlib.pyplot as plt

np.random.seed(0)

days = np.arange(1, 31)
temperature = 25 + np.random.randn(30) * 2   # dữ liệu ngẫu nhiên

plt.plot(days, temperature, marker='o', label="Nhiệt độ")

# Trendline
coef = np.polyfit(days, temperature, 1)
trend = np.polyval(coef, days)
plt.plot(days, trend, label="Xu hướng", linestyle="--")

# Spikes bất thường
spike_days = [5, 18, 27]
spike_values = temperature[spike_days]
plt.scatter(spike_days, spike_values, color="red", label="Biến động mạnh", s=100)

# Mốc đặc biệt
plt.axvline(15, color="green", linestyle=":", label="Mốc ngày 15")

plt.title("Chuỗi thời gian nhiệt độ theo ngày")
plt.xlabel("Ngày")
plt.ylabel("Nhiệt độ (°C)")
plt.legend()
plt.grid(True, linestyle="--")

plt.show()
