import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# 参数定义
aP, aI, aS = 0.01, 0.01, 0.01
bI, bS = 0.02, 0.02
cP, cG = 0.02, 0.02
dP, dI, dS, dG = 0.01, 0.015, 0.02, 0.02
rP, rI, rS, rG = 0.05, 0.03, 0.01, 0.07
kP, kI, kS, kG = 4500, 22500, 2700, 45000

# 初始数量
P0, I0, S0, G0 = 450, 900, 225, 1350

# 设置时长
T = 100  # 总时间
dt = 0.1  # 步长
time = np.arange(0, T, dt)

# 微分方程组
def ecosystem(y, t):
    P, G, I, S = y
    dP_dt = rP * P * (1 - P / kP) - bI * P * I - dP * P
    dG_dt = rG * G * (1 - G / kG) - cP * P * G - dG * G
    dI_dt = rI * I * (1 - I / kI) - bS * I * S - aP * P * I - dI * I
    dS_dt = rS * S * (1 - S / kS) - aI * I * S - dS * S
    return [dP_dt, dG_dt, dI_dt, dS_dt]

# 初始条件
initial_conditions = [P0, G0, I0, S0]

# 求解微分方程
solution = odeint(ecosystem, initial_conditions, time)
P, G, I, S = solution.T

# 绘制结果
plt.figure(figsize=(10, 6))
plt.plot(time, P, label='Crop (P)')
#plt.plot(time, G, label='Weed (G)')
plt.plot(time, I, label='Primary Consumer (I)')
plt.plot(time, S, label='Secondary Consumer (S)')
plt.legend()
plt.xlabel('Time')
plt.ylabel('Population size')
plt.title('Ecosystem population dynamics (odeint)')
plt.grid(True)
plt.show()
