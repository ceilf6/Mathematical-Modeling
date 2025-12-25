import numpy as np
import matplotlib.pyplot as plt
import math
from mpl_toolkits.mplot3d import Axes3D

#基础
z=[(7,1),(6,2),(2,3),(8,4),(3,6),(4,7)]

m=[(8,7),(7,8)]


mapp=[[0]*10 for i in range(10)]

p=[[0]*10 for _ in range(10)]
for i in range(10):
    for  j in range(10):
        if i<5 and j<5:
            p[i][j]=0.1
        elif i>=5 and j>=5:
            p[i][j]=0.4
        elif i>=5 and j<5:
            p[i][j]=0.2
        else:
            p[i][j]=0.2

r=[[0]*10 for _ in range(10)]
for i in range(10):
    for j in range(10):
        if (i==4 or i==5) and (j==5 or j== 6 or j==7):
            r[i][j]=4
        else:
            r[i][j]=3.76




def D(point1,point2):
    x1,y1=point1#解包
    x2,y2=point2
    d=math.sqrt((x1-x2)**2+(y1-y2)**2)
    return d
    
def Dinfructure(point):
    s=0
    for i in range(len(z)):
        s+=D(point,z[i])
    return s/4

def Dhazurd(point):
    s=0
    for i in range(len(m)):
        s+=D(point,m[i])
    return s/len(m)

def Y(point):
    x,y=point
    pp=p[x][y]
    rr=r[x][y]
    s=-0.4*Dinfructure(point)+0.3*Dhazurd(point)-0.2*pp+0.1*rr
    return s

maxk=-float('inf')
maxx=-float('inf')
maxy=-float('inf')
for i in range(10):
    for j in range(10):
        k=Y((i,j))
        mapp[i][j]=round(k,2)
        if k>maxk and (i,j) not in z:
            maxk=k
            maxx=i
            maxy=j


# 敏感性分析函数
def sensitivity_analysis(weight_name, weight_values):
    results = []
    for weight_value in weight_values:
        # 调整权重
        if weight_name == 'infrastructure':
            infra_weight = weight_value
            hazard_weight = 0.3
            prob_weight = -0.2
            profit_weight = 0.1
        elif weight_name == 'hazard':
            infra_weight = -0.4
            hazard_weight = weight_value
            prob_weight = -0.2
            profit_weight = 0.1
        elif weight_name == 'prob':
            infra_weight = -0.4
            hazard_weight = 0.3
            prob_weight = weight_value
            profit_weight = 0.1
        elif weight_name == 'profit':
            infra_weight = -0.4
            hazard_weight = 0.3
            prob_weight = -0.2
            profit_weight = weight_value
        
        # 更新宜居性计算公式
        def Y(point):
            x, y = point
            pp = p[x][y]
            rr = r[x][y]
            s = (
                infra_weight * Dinfructure(point) +
                hazard_weight * Dhazurd(point) +
                prob_weight * pp +
                profit_weight * rr
            )
            return s
        
        # 重新计算宜居性分布
        mapp = [[round(Y((i, j)), 2) for j in range(10)] for i in range(10)]
        results.append(np.array(mapp))
    
    return results, weight_values

# 设置权重调整范围
infra_values = np.linspace(-0.6, -0.2, 5)  # 基础设施距离权重范围
hazard_values = np.linspace(0.1, 0.5, 5)   # 极端天气距离权重范围
prob_values = np.linspace(-0.3, -0.1, 5)   # 极端天气概率权重范围
profit_values = np.linspace(0.05, 0.15, 5) # 利润率权重范围

# 分别运行敏感性分析
infra_results, infra_range = sensitivity_analysis('infrastructure', infra_values)
hazard_results, hazard_range = sensitivity_analysis('hazard', hazard_values)
prob_results, prob_range = sensitivity_analysis('prob', prob_values)
profit_results, profit_range = sensitivity_analysis('profit', profit_values)
'''
# 绘制敏感性分析结果
def plot_results(results, weight_range, title):
    fig, axes = plt.subplots(1, len(results), figsize=(15, 5))
    for i, ax in enumerate(axes):
        im = ax.imshow(results[i], cmap='viridis', interpolation='nearest')
        ax.set_title(f"Weight = {round(weight_range[i], 2)}")
        ax.set_xticks(range(10))
        ax.set_yticks(range(10))
        ax.grid(visible=True, linestyle='--', linewidth=0.5)
    fig.suptitle(title)
    plt.colorbar(im, ax=axes.ravel().tolist(), shrink=0.5)
    plt.show()

# 绘制各参数敏感性分析图
plot_results(infra_results, infra_range, "Sensitivity Analysis: Infrastructure Weight")
plot_results(hazard_results, hazard_range, "Sensitivity Analysis: Hazard Weight")
plot_results(prob_results, prob_range, "Sensitivity Analysis: Probability Weight")
plot_results(profit_results, profit_range, "Sensitivity Analysis: Profit Weight")
'''
'''
def plot_all_results(results_dict, weight_ranges, titles):
    """
    将所有参数敏感性分析的结果集中到一张图。
    :param results_dict: 包含每种分析结果的字典，键为参数名称，值为结果列表。
    :param weight_ranges: 包含每种参数权重范围的字典，键为参数名称，值为权重范围。
    :param titles: 包含每种参数的标题字典，键为参数名称，值为标题。
    """
    num_params = len(results_dict)
    fig, axes = plt.subplots(num_params, len(next(iter(results_dict.values()))), figsize=(15, 5 * num_params))
    
    for i, (param, results) in enumerate(results_dict.items()):
        for j, result in enumerate(results):
            ax = axes[i, j] if num_params > 1 else axes[j]
            im = ax.imshow(result, cmap='viridis', interpolation='nearest')
            ax.set_title(f"{titles[param]} (Weight = {round(weight_ranges[param][j], 2)})")
            ax.set_xticks(range(10))
            ax.set_yticks(range(10))
            ax.grid(visible=True, linestyle='--', linewidth=0.5)
    
    fig.suptitle("Sensitivity Analysis for All Parameters", fontsize=16)
    fig.tight_layout()
    cbar = fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.5)
    cbar.set_label("Livability Score")
    plt.show()

# 汇总所有结果
results_dict = {
    'infrastructure': infra_results,
    'hazard': hazard_results,
    'prob': prob_results,
    'profit': profit_results
}
weight_ranges = {
    'infrastructure': infra_range,
    'hazard': hazard_range,
    'prob': prob_range,
    'profit': profit_range
}
titles = {
    'infrastructure': "Infrastructure Weight",
    'hazard': "Hazard Weight",
    'prob': "Probability Weight",
    'profit': "Profit Weight"
}

# 绘制集中在一张图的敏感性分析结果
plot_all_results(results_dict, weight_ranges, titles)
'''
def plot_all_results_with_labels(results_dict, weight_ranges, titles):
    """
    将所有参数敏感性分析的结果集中到一张图，并在左侧添加权重名称。
    :param results_dict: 包含每种分析结果的字典，键为参数名称，值为结果列表。
    :param weight_ranges: 包含每种参数权重范围的字典，键为参数名称，值为权重范围。
    :param titles: 包含每种参数的标题字典，键为参数名称，值为标题。
    """
    num_params = len(results_dict)
    num_weights = len(next(iter(results_dict.values())))
    fig, axes = plt.subplots(num_params, num_weights, figsize=(15, 5 * num_params))
    
    # 确保 axes 是二维数组
    if num_params == 1:
        axes = [axes]
    
    for i, (param, results) in enumerate(results_dict.items()):
        for j, result in enumerate(results):
            ax = axes[i][j] if num_params > 1 else axes[j]
            im = ax.imshow(result, cmap='viridis', interpolation='nearest')
            if j == 0:
                # 在最左侧添加权重名称
                ax.set_ylabel(titles[param], fontsize=12, labelpad=10)
            ax.set_title(f"Weight = {round(weight_ranges[param][j], 2)}", fontsize=10)
            ax.set_xticks(range(10))
            ax.set_yticks(range(10))
            ax.grid(visible=True, linestyle='--', linewidth=0.5)
    
    # 调整整体布局
    fig.suptitle("Sensitivity Analysis for All Parameters", fontsize=16)
    fig.tight_layout(rect=[0, 0, 1, 0.95])  # 保留顶部标题空间
    cbar = fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.5)
    cbar.set_label("Livability Score")
    plt.show()

# 汇总所有结果
results_dict = {
    'infrastructure': infra_results,
    'hazard': hazard_results,
    'prob': prob_results,
    'profit': profit_results
}
weight_ranges = {
    'infrastructure': infra_range,
    'hazard': hazard_range,
    'prob': prob_range,
    'profit': profit_range
}
titles = {
    'infrastructure': "Infrastructure Weight",
    'hazard': "Hazard Weight",
    'prob': "Probability Weight",
    'profit': "Profit Weight"
}

# 绘制敏感性分析结果，权重名称显示在左侧
plot_all_results_with_labels(results_dict, weight_ranges, titles)
