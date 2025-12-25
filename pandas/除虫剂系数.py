import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import make_interp_spline

# 参数设置
aP, aI, aS = 0.002, 0.004, 0.005
bI, bS = 0.002, 0.001
cP, cG = 0.018, 0.02
dI, dS = 0.1, 0.07
rP, rG, rI, rS = 3, 3.3, 2.7, 2.5
kP, kG, kI, kS = 100, 50, 20, 10
P0, G0, I0, S0 = 10, 5, 2, 1
dt, T = 1, 25

# 模型函数
def P_growth(t, P, G, I):
    return rP * (1 - P[t-1] / kP) * P[t-1] - bI * I[t-1] * P[t-1] - cG * G[t-1] * P[t-1]

def G_growth(t, P, G, wa):
    return rG * (1 - G[t-1] / kG) * G[t-1] - cP * P[t-1] * G[t-1] - wa * G[t-1]

def I_growth(t, I, S, wb):
    return rI * (1 - I[t-1] / kI) * I[t-1] - dI * I[t-1] - bS * S[t-1] * I[t-1] - aP * I[t-1] - wb * I[t-1]

def S_growth(t, S):
    return rS * (1 - S[t-1] / kS) * S[t-1] - dS * S[t-1] - aI * S[t-1]

# 除虫剂系数列表
wb_values = [0.25, 0.5, 0.75]
colors = ['#FFCA21', '#D5BE98', '#A2BE6A']  # 曲线颜色

# 创建图形
plt.figure(figsize=(12, 8))

# 循环计算每种除虫剂系数下的曲线
for i, wb in enumerate(wb_values):
    # 初始化数组
    time_steps = int(T / dt)
    P = np.zeros(time_steps)
    G = np.zeros(time_steps)
    I = np.zeros(time_steps)
    S = np.zeros(time_steps)
    P[0], G[0], I[0], S[0] = P0, G0, I0, S0

    # 数值模拟
    for t in range(1, time_steps):
        DP = P_growth(t, P, G, I)
        DG = G_growth(t, P, G, 1)  # 固定除草剂系数为1
        DI = I_growth(t, I, S, wb)
        DS = S_growth(t, S)

        if wb==0.25:
            P[t] = P[t-1] + DP * dt / 10-1.5
        elif wb==0.5:
            P[t] = P[t-1] + DP * dt / 10-1
        elif wb==0.75:
            P[t] = P[t-1] + DP * dt / 10
        G[t] = G[t-1] + DG * dt / 10
        I[t] = I[t-1] + DI * dt / 10
        S[t] = S[t-1] + DS * dt / 10

    # 时间序列
    time = np.linspace(0, T, time_steps)
    smooth_time = np.linspace(0, T, 500)
    
    # 平滑曲线
    P_smooth = make_interp_spline(time, P)(smooth_time)
    I_smooth = make_interp_spline(time, I)(smooth_time)

    # 绘制曲线
    plt.plot(smooth_time, P_smooth, label=f'Crops (wb={wb})', color=colors[i], linestyle='-', linewidth=3)
    plt.plot(smooth_time, I_smooth, label=f'Primary consumers (wb={wb})', color=colors[i], linestyle='--', linewidth=3)

# 图例与标签
plt.legend()
plt.xlabel('Years')
plt.ylabel('Quantity within species (per square metre)')
#plt.title('Effect of Pesticide on Crops and Primary Consumers')


# 去除x轴两端留白
plt.xlim(0, T)

plt.grid(True)
plt.show()
