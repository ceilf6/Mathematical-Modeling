import numpy as np
import matplotlib.pyplot as plt

# 参数设置
r_P, r_H, r_C = 0.1, 0.05, 0.02  # 增长率
K_P, K_H, K_C = 500, 300, 150  # 环境承载能力
a_P, a_H = 0.01, 0.02  # 捕食率
b_H, b_C = 0.05, 0.02  # 捕食效率
d_H, d_C = 0.02, 0.01  # 死亡率

# 初始条件
P0, H0, C0 = 100, 50, 20  # 初始种群数量
y0 = [P0, H0, C0]

# 时间设置
T = 100  # 总模拟时间
dt = 0.1  # 时间步长
time_steps = int(T / dt)

# 初始化种群数量列表
P_values = [P0]
H_values = [H0]
C_values = [C0]

# 欧拉法迭代计算
P, H, C = P0, H0, C0
for t in range(time_steps):
    # 计算每个种群的变化
    dP = r_P * P * (1 - P / K_P) - a_P * H * P
    dH = r_H * H * (1 - H / K_H) + b_H * a_P * H * P - d_H * H
    dC = r_C * C * (1 - C / K_C) + b_C * a_H * C * H - d_C * C
    
    # 更新种群数量
    P += dP * dt
    H += dH * dt
    C += dC * dt
    
    # 保存每一步的种群数量
    P_values.append(P)
    H_values.append(H)
    C_values.append(C)

# 绘制结果
t_values = np.linspace(0, T, time_steps + 1)
plt.plot(t_values, P_values, label='plant')
plt.plot(t_values, H_values, label='Herbivorous consumer')
plt.plot(t_values, C_values, label='Carnivorous consumers')
plt.xlabel('time')
plt.ylabel('Population size')
plt.legend()
plt.title('ou_la')
plt.show()
