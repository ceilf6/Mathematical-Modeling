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
    print(CI)
    RI_dict = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.9, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45}
    RI = RI_dict.get(n, 1.45)
    CR = CI / RI if RI else 0
    return weights, CR

def input_matrix(size, label):#输入矩阵函数

    print(f"请输入{label}判断矩阵 ({size}x{size}):")
    matrix = []
    for i in range(size):
        row = list(map(float, input(f"第 {i+1} 行: ").split()))
        if len(row) != size:
            raise ValueError(f"每行必须输入 {size} 个值。")
        matrix.append(row)
    return np.array(matrix)

def main():
    # 输入准则层信息

    n_criteria = 4#int(input("请输入准则数量: "))
    '''
    criteria_matrix = input_matrix(n_criteria, "准则层")
    '''
    criteria_matrix=[[1,0.33,0.2,0.14],
            [3,1,0.33,0.2],
            [5,3,1,0.33],
            [7,5,3,1]
            ]
    
    criteria_matrix=np.array(criteria_matrix)
    # 计算准则层权重和一致性检验
    criteria_weights, criteria_CR = ahp(criteria_matrix)
    if criteria_CR >= 0.1:
        print(f"准则层一致性比率 CR={criteria_CR:.3f} 不满足要求，请重新输入判断矩阵。")
        return
    print(f"准则层权重: {criteria_weights}")

    # 输入每个准则下的方案判断矩阵
    n_alternatives = int(input("请输入备选方案数量: "))
    alternative_weights = []

    for i in range(n_criteria):
        print(f"\n处理准则 C{i+1}...")
        alt_matrix = input_matrix(n_alternatives, f"准则 C{i+1} 下的备选方案")
        alt_weights, alt_CR = ahp(alt_matrix)
        print(alt_CR)
        if alt_CR >= 0.1:
            print(f"准则 C{i+1} 的一致性比率 CR={alt_CR:.3f} 不满足要求，请重新输入判断矩阵。")
            return
        alternative_weights.append(alt_weights)

    # 综合权重计算
    alternative_weights = np.array(alternative_weights)
    final_weights = criteria_weights @ alternative_weights
    print(f"\n综合权重: {final_weights}")

    # 输出最终排序
    ranking = np.argsort(-final_weights) + 1
    print(f"最终优先级排序: {ranking}")

if __name__ == "__main__":
    main()
