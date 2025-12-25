import numpy as np

def ahp(judgment_matrix):
    norm_matrix = judgment_matrix / judgment_matrix.sum(axis=0)
    weights = norm_matrix.mean(axis=1)
    eigvals, _ = np.linalg.eig(judgment_matrix)
    lambda_max = max(eigvals.real)
    n = judgment_matrix.shape[0]
    CI = (lambda_max - n) / (n - 1)
    RI_dict = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    RI = RI_dict.get(n, 1.45)
    CR = CI / RI if RI else 0
    return weights, CR

def sensitivity_analysis(criteria_weights, alternative_weights, delta=0.05):
    n_criteria = len(criteria_weights)
    sensitivity_results = []

    for i in range(n_criteria):
        perturbed_weights = criteria_weights.copy()

        # 增加和减少权重
        for adjustment in [-delta, delta]:
            perturbed_weights[i] += adjustment
            perturbed_weights = perturbed_weights / perturbed_weights.sum()  # 归一化
            
            # 综合权重计算
            final_weights = perturbed_weights @ alternative_weights
            
            # 保存结果
            sensitivity_results.append({
                'criteria': i + 1,
                'adjustment': adjustment,
                'perturbed_weights': perturbed_weights,
                'final_weights': final_weights,
                'ranking': np.argsort(-final_weights) + 1
            })

    return sensitivity_results

# 示例输入
criteria_matrix = np.array([
    [1, 0.33, 0.2, 0.14],
    [3, 1, 0.33, 0.2],
    [5, 3, 1, 0.33],
    [7, 5, 3, 1]
])

criteria_weights, criteria_CR = ahp(criteria_matrix)
if criteria_CR >= 0.1:
    raise ValueError("准则层判断矩阵的一致性比率不满足要求，请调整矩阵。")

# 示例方案层权重
alternative_weights = np.array([
    [0.4, 0.3, 0.3],
    [0.5, 0.25, 0.25],
    [0.3, 0.4, 0.3],
    [0.2, 0.5, 0.3]
])

# 敏感性分析
sensitivity_results = sensitivity_analysis(criteria_weights, alternative_weights, delta=0.1)

# 输出分析结果
for result in sensitivity_results:
    print(f"准则 {result['criteria']} 权重调整: {result['adjustment']:+.2f}")
    print(f"调整后权重: {result['perturbed_weights']}")
    print(f"综合权重: {result['final_weights']}")
    print(f"优先级排序: {result['ranking']}\n")
