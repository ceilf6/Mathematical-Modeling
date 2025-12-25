import numpy as np
import matplotlib.pyplot as plt

# 参数定义
params = {
    'r_P': 0.5, 'K_P': 1000, 'a_PH': 0.01, 'beta': 0.02, 'gamma': 0.1,
    'r_H': 0.3, 'K_H': 500, 'a_HS': 0.02,
    'r_S': 0.2, 'K_S': 200, 'd_S': 0.05,
    'k_C': 0.1, 'r_B': 0.3, 'K_B': 100, 'a_BH': 0.02,
    'delta': 0.01, 'eta': 0.05
}

# 微分方程组
def ecosystem_model(t, y, params):
    P, H, S, C, B, R = y
    dP = params['r_P'] * P * (1 - P / params['K_P']) - params['a_PH'] * P * H + params['beta'] * R - params['gamma'] * C
    dH = params['r_H'] * H * (1 - H / params['K_H']) + params['a_PH'] * P * H - params['a_HS'] * H * S
    dS = params['r_S'] * S * (1 - S / params['K_S']) + params['a_HS'] * H * S - params['d_S'] * S
    dC = -params['k_C'] * C
    dB = params['r_B'] * B * (1 - B / params['K_B']) - params['a_BH'] * B * H
    dR = -params['delta'] * R + params['eta']
    return [dP, dH, dS, dC, dB, dR]

# 数值模拟
from scipy.integrate import solve_ivp
t_span = (0, 200)
y0 = [500, 50, 20, 10, 5, 50]  # 初始条件
sol = solve_ivp(ecosystem_model, t_span, y0, args=(params,), dense_output=True)

# 绘图
t = np.linspace(0, 200, 500)
y = sol.sol(t)
plt.plot(t, y.T)
plt.legend(['P (Producer)', 'H (Herbivore)', 'S (Secondary Consumer)', 'C (Chemical)', 'B (Bats)', 'R (Soil)'])
plt.xlabel('Time')
plt.ylabel('Population/Concentration')
plt.title('Ecosystem Dynamics')
plt.show()
