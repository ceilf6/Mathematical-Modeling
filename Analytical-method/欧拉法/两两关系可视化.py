import numpy as np
import matplotlib.pyplot as plt

# 参数定义
r_I_max = 1.0  # 初级消费者最大增长速率
K_S = 10       # 杀虫剂的阈值浓度
r_G_max = 1.0  # 杂草最大增长速率
K_W = 10       # 除草剂的阈值浓度

# 自变量范围
S = np.linspace(0, 20, 100)  # 杀虫剂浓度
W = np.linspace(0, 20, 100)  # 除草剂浓度

# 表达式计算
r_I = r_I_max * (1 - S / K_S)  # r_I(S)
r_I[r_I < 0] = 0              # 确保增长速率非负

r_G = r_G_max * (1 - W / K_W)  # r_G(W)
r_G[r_G < 0] = 0              # 确保增长速率非负

# 绘制 S(t) 与 r_I(S(t)) 的关系图
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(S, r_I, label=r'$r_I(S) = r_I^{max} \cdot \left(1 - \frac{S(t)}{K_S}\right)$', color='b')
plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
#plt.title('S(t) 与 r_I(S(t)) 的关系', fontsize=14)
#plt.xlabel('杀虫剂浓度 S(t)', fontsize=12)
#plt.ylabel('初级消费者增长速率 $r_I(S)$', fontsize=12)
plt.legend(fontsize=10)
plt.grid()

# 绘制 W(t) 与 r_G(W(t)) 的关系图
plt.subplot(1, 2, 2)
plt.plot(W, r_G, label=r'$r_G(W) = r_G^{max} \cdot \left(1 - \frac{W(t)}{K_W}\right)$', color='g')
plt.axhline(0, color='gray', linestyle='--', linewidth=0.8)
#plt.title('W(t) 与 r_G(W(t)) 的关系', fontsize=14)
#plt.xlabel('除草剂浓度 W(t)', fontsize=12)
#plt.ylabel('杂草增长速率 $r_G(W)$', fontsize=12)
plt.legend(fontsize=10)
plt.grid()

# 显示图形
plt.tight_layout()
plt.show()
