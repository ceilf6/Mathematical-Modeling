import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Lotka-Volterra方程的定义
def lotka_volterra(y, t, alpha, beta, delta, gamma):
    x, z = y  # x为猎物种群，z为捕食者种群
    dxdt = alpha * x - beta * x * z  # 猎物的变化率
    dzdt = delta * x * z - gamma * z  # 捕食者的变化率
    return [dxdt, dzdt]

# 参数定义
alpha = 0.1  # 猎物的自然增长率
beta = 0.02  # 捕食率
delta = 0.01  # 捕食者转化效率
gamma = 0.1  # 捕食者的自然死亡率

# 初始条件
x0 = 40  # 初始猎物种群
z0 = 9   # 初始捕食者种群
y0 = [x0, z0]  # 初始状态

# 时间区间
t = np.linspace(0, 200, 1000)  # 模拟时间范围

# 求解微分方程
result = odeint(lotka_volterra, y0, t, args=(alpha, beta, delta, gamma))

# 提取结果
x, z = result.T  # 分别为猎物种群和捕食者种群

# 绘制种群随时间变化的图像
plt.figure(figsize=(12, 6))
plt.plot(t, x, label="Prey", color='b')
plt.plot(t, z, label="Predator", color='r')
plt.title("Lotka-Volterra", fontsize=16)
plt.xlabel("Time", fontsize=14)
plt.ylabel("Population", fontsize=14)
plt.legend(fontsize=12)
plt.grid()
plt.show()

# 绘制相图（捕食者种群 vs 猎物种群）
plt.figure(figsize=(8, 6))
plt.plot(x, z, color='purple')
plt.title("Prey vs Predator", fontsize=16)
plt.xlabel("Prey", fontsize=14)
plt.ylabel("Predator", fontsize=14)
plt.grid()
plt.show()
