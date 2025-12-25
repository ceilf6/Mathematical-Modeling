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


W_p=0.5#农药对初级消费者对影响，表示每单位农作物可以支持多少初级消费者


# 设置时间步长和最大时间
dt = 0.1  # 时间步长
T = 100  # 总时间
time_steps = int(T / dt)  # 计算时间总步数

# 初始化种群数量
P = np.zeros(time_steps)
G = np.zeros(time_steps)
I = np.zeros(time_steps)
C = np.zeros(time_steps)

P[0], G[0], I[0], C[0] = P0, G0, I0, C0  # 设置初始种群数量

# 模拟过程
for t in range(1, time_steps):
    # 计算每个物种的变化（使用欧拉法）
    dP = r_P * P[t-1] * (1 - P[t-1] / K_P) - a_P * G[t-1] * P[t-1] - b_P * I[t-1] * P[t-1]
    dG = r_G * G[t-1] * (1 - G[t-1] / K_G) - a_G * P[t-1] * G[t-1] - gamma_W * W_t * G[t-1]
    dI = r_I * I[t-1] * (1 - I[t-1] / K_I) + b_I * a_P * I[t-1] * P[t-1] - d_I * I[t-1] - gamma_S * S_t * I[t-1]
    dC = r_C * C[t-1] * (1 - C[t-1] / K_C) + b_C * a_H * C[t-1] * I[t-1] - d_C * C[t-1]


    # 更新每个物种的种群数量
    P[t] = P[t-1] + dP * dt
    G[t] = G[t-1] + dG * dt
    '''
    if I[t-1] + dI * dt==W_p*P[t]:
    '''
    I[t] = I[t-1] + dI * dt
    C[t] = C[t-1] + dC * dt

# 绘制结果
plt.figure(figsize=(10,6))
plt.plot(np.linspace(0, T, time_steps), P, label='crop')
plt.plot(np.linspace(0, T, time_steps), G, label='weed')
plt.plot(np.linspace(0, T, time_steps), I, label='Primary consumer')
plt.plot(np.linspace(0, T, time_steps), C, label='Secondary consumer')
plt.legend()
plt.xlabel('time')
plt.ylabel('Population size')
plt.title('Ecosystem population dynamics')
plt.grid(True)
plt.show()




plt.figure(figsize=(12, 8))
plt.hist(P, bins=30, alpha=0.6, label='Crop')
plt.hist(G, bins=30, alpha=0.6, label='Weed')
plt.hist(I, bins=30, alpha=0.6, label='Primary Consumer')
plt.hist(C, bins=30, alpha=0.6, label='Secondary Consumer')
plt.legend()
plt.xlabel('Population Size')
plt.ylabel('Frequency')
plt.title('Population Distribution')
plt.show()





# 初始化变量名和对应数据
variables = {'Crop (P)': P, 'Weed (G)': G, 'Primary Consumer (I)': I, 'Secondary Consumer (C)': C}




# 绘制 P 和 I 的关系图
plt.figure(figsize=(8, 6))
plt.plot(I, P, label='Relationship between P (Crop) and I (Primary Consumer)', color='purple')
plt.xlabel('Primary Consumer Population (I)')
plt.ylabel('Crop Population (P)')
plt.title('Relationship between Crop and Primary Consumer Populations')
plt.legend()
plt.grid(True)
plt.show()




# 绘制 P 和 I 的关系图
plt.figure(figsize=(8, 6))
plt.plot(C, I, label='Relationship between P (Crop) and I (Primary Consumer)', color='purple')
plt.xlabel('C')
plt.ylabel('Primary Consumer Population (I)')
plt.title('Relationship between Crop and Primary Consumer Populations')
plt.legend()
plt.grid(True)
plt.show()



from pandas.plotting import lag_plot
import matplotlib.pyplot as plt

# 创建 1 行 4 列的子图布局
fig, axes = plt.subplots(1, 4, figsize=(24, 6))  # 设置图像宽高

# 绘制每个物种的滞后图
lag_plot(pd.Series(P), ax=axes[0], c='#578B38')
axes[0].set_title('Lag Plot: Crop')

lag_plot(pd.Series(G), ax=axes[1], c='#578B38')
axes[1].set_title('Lag Plot: Weed')

lag_plot(pd.Series(I), ax=axes[2], c='#578B38')
axes[2].set_title('Lag Plot: Primary Consumer')

lag_plot(pd.Series(C), ax=axes[3], c='#578B38')
axes[3].set_title('Lag Plot: Secondary Consumer')

# 调整布局并显示
plt.tight_layout()
plt.show()
