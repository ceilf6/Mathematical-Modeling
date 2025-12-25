from scipy.integrate import odeint
import numpy as np
import matplotlib.pyplot as plt

# 定义微分方程
def lotka_volterra(y, t, r_P, r_H, r_C, a_P, a_H, K_P, K_H, K_C, b_H, b_C, d_H, d_C):
    P, H, C = y
    dPdt = r_P * P * (1 - P / K_P) - a_P * H * P
    dHdt = r_H * H * (1 - H / K_H) + b_H * a_P * H * P - d_H * H
    dCdt = r_C * C * (1 - C / K_C) + b_C * a_H * C * H - d_C * C
    return [dPdt, dHdt, dCdt]

# 初始条件
P0, H0, C0 = 100, 50, 20
y0 = [P0, H0, C0]

# 时间步长
t = np.linspace(0, 100, 1000)

# 设置参数
r_P, r_H, r_C = 0.1, 0.05, 0.02
K_P, K_H, K_C = 500, 300, 150
a_P, a_H = 0.01, 0.02
b_H, b_C = 0.05, 0.02
d_H, d_C = 0.02, 0.01

# 求解微分方程
solution = odeint(lotka_volterra, y0, t, args=(r_P, r_H, r_C, a_P, a_H, K_P, K_H, K_C, b_H, b_C, d_H, d_C))

# 绘制结果
plt.plot(t, solution[:, 0], label="植物")
plt.plot(t, solution[:, 1], label="草食性消费者")
plt.plot(t, solution[:, 2], label="肉食性消费者")
plt.legend()
plt.xlabel("时间")
plt.ylabel("种群数量")
plt.title("生态系统种群动态")
plt.show()
