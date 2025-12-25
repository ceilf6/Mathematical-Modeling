import numpy as np

def ahp(judgment_matrix):
    # 归一化判断矩阵
    norm_matrix = judgment_matrix / judgment_matrix.sum(axis=0)
    # 计算权重向量
    weights = norm_matrix.mean(axis=1)
    # 计算一致性比率
    eigvals, _ = np.linalg.eig(judgment_matrix)
    lambda_max = max(eigvals.real)
    n = judgment_matrix.shape[0]
    CI = (lambda_max - n) / (n - 1)
    RI_dict = {1: 0, 2: 0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    RI = RI_dict.get(n, 1.45)
    CR = CI / RI if RI else 0
    return weights, CR


# 输入判断矩阵
criteria_matrix = np.array([
    [1, 3, 5, 0.5],
    [1/3, 1, 3, 0.2],
    [1/5, 1/3, 1, 0.14],
    [2, 5, 7, 1]
])



# 计算准则层权重
criteria_weights, criteria_CR = ahp(criteria_matrix)
print("准则层权重:", criteria_weights)
print("准则层一致性比率 CR:", criteria_CR)

# 输入历史价值（C1）下的判断矩阵
c1_matrix = np.array([
    [1, 1/3, 5],
    [3, 1, 7],
    [1/5, 1/7, 1]
])

# 计算 C1 下备选方案的权重
c1_weights, c1_CR = ahp(c1_matrix)
print("历史价值（C1）权重:", c1_weights)
print("历史价值（C1）一致性比率 CR:", c1_CR)

# 综合计算
alternative_weights = np.array([
    c1_weights,
    [0.4, 0.4, 0.2],  # 假设 C2 的权重
    [0.5, 0.3, 0.2],  # 假设 C3 的权重
    [0.6, 0.3, 0.1]   # 假设 C4 的权重
])
final_weights = criteria_weights @ alternative_weights
print("综合权重:", final_weights)
