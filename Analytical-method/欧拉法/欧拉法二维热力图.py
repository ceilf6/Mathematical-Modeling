import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
import pandas as pd

# 初始化参数
r_P, r_G, r_I, r_C = 0.05, 0.1, 0.5, 0.05  # 各物种的自然增长率
K_P, K_G, K_I, K_C = 500, 300, 200, 150  # 各物种的环境承载能力
a_P, a_G, a_H, b_P, b_I, b_C = 0.01, 0.01, 0.01, 0.02, 0.02, 0.03  # 竞争和捕食系数
d_I, d_C = 0.02, 0.01  # 各物种的死亡率
gamma_W, gamma_S = 0.05, 0.05  # 农药对杂草和初级消费者的影响系数
W_t, S_t = 0.1, 0.1  # 初始农药浓度
P0, G0, I0, C0 = 100, 50, 20, 10  # 初始种群数量

# 设置时间步长和最大时间
dt = 0.1  # 时间步长
T = 100  # 总时间
time_steps = int(T / dt)  # 计算时间总步数

# 模拟温度随时间变化的情况
T_max = 10  # 温度的最大波动幅度
T_mean = 20  # 温度的平均值
T_period = 24  # 温度周期（假设为一天24小时）

# 温度函数：假设温度随时间变化
def temperature(t):
    return T_max * np.sin(2 * np.pi * t / T_period) + T_mean

# 初始化种群数量
P = np.zeros(time_steps)
G = np.zeros(time_steps)
I = np.zeros(time_steps)
C = np.zeros(time_steps)

P[0], G[0], I[0], C[0] = P0, G0, I0, C0  # 设置初始种群数量

# 初始化种群变化数据
population_data = np.zeros((time_steps, 4))  # 用于存储每个时间步长的数据（4种物种）

# 模拟过程
for t in range(1, time_steps):
    temp = temperature(t)  # 当前时间的温度

    # 计算每个物种的变化（使用欧拉法）
    r_P_temp = r_P * (1 + 0.1 * (temp - T_mean))  # 温度对作物的影响
    r_G_temp = r_G * (1 + 0.1 * (temp - T_mean))  # 温度对杂草的影响
    r_I_temp = r_I * (1 + 0.1 * (temp - T_mean))  # 温度对初级消费者的影响
    r_C_temp = r_C * (1 + 0.1 * (temp - T_mean))  # 温度对次级消费者的影响

    dP = r_P_temp * P[t-1] * (1 - P[t-1] / K_P) - a_P * G[t-1] * P[t-1] - b_P * I[t-1] * P[t-1]
    dG = r_G_temp * G[t-1] * (1 - G[t-1] / K_G) - a_G * P[t-1] * G[t-1] - gamma_W * W_t * G[t-1]
    dI = r_I_temp * I[t-1] * (1 - I[t-1] / K_I) + b_I * a_P * I[t-1] * P[t-1] - d_I * I[t-1] - gamma_S * S_t * I[t-1]
    dC = r_C_temp * C[t-1] * (1 - C[t-1] / K_C) + b_C * a_H * C[t-1] * I[t-1] - d_C * C[t-1]

    # 更新每个物种的种群数量
    P[t] = P[t-1] + dP * dt
    G[t] = G[t-1] + dG * dt
    I[t] = I[t-1] + dI * dt
    C[t] = C[t-1] + dC * dt

    # 记录当前时间步长的数据
    population_data[t, 0] = P[t]
    population_data[t, 1] = G[t]
    population_data[t, 2] = I[t]
    population_data[t, 3] = C[t]

# 绘制热力图
plt.figure(figsize=(12, 6))
plt.imshow(population_data.T, aspect='auto', cmap='viridis', extent=[0, T, 0, 4])
plt.colorbar(label='Population size')
plt.xticks(np.linspace(0, time_steps, 6), labels=np.linspace(0, T, 6))
plt.yticks([0, 1, 2, 3], ['Crop', 'Weed', 'Primary consumer', 'Secondary consumer'])
plt.xlabel('Time')
plt.title('Population Dynamics with Temperature Influence')
plt.grid(True)
plt.show()
