import numpy as np
import matplotlib.pyplot as plt
import math
import pandas as pd
import random

countries=['Cuba','India']

P={}
P['Cuba']=1.79
P['India']=8.449

GDP={}
GDP['Cuba']=9500
GDP['India']=2400

GDP_avg=18000#单位：美元

#经济占比权重系数
a={}
a['Cuba']=0.6
a['India']=0.6

#该地区极端天气导致预期损失系数
LC={}
LC['Cuba']=0.01
LC['India']=0.02

#区域投保人初始财富
w={}
CL1=[random.randint(20000,700000) for _ in range(10)]
CL2=[random.randint(5000,20000) for _ in range(40)]
CL3=[random.randint(500,2000) for _ in range(50)]
w['Cuba']=CL1+CL2+CL3
IL1=[random.randint(10000,500000) for _ in range(5)]
IL2=[random.randint(500,10000) for _ in range(35)]
IL3=[random.randint(0,500) for _ in range(60)]
w['India']=IL1+IL2+IL3

IC0={}
IC0['Cuba']=712.5
IC0['India']=180
IC={}
#2.保单保费
def ic(country):
    ic=IC0[country]*(1+P[country])*(1+a[country]*GDP[country]/GDP_avg)*(1+LC[country])
    IC[country]=ic

for i in countries:
    ic(i)
    print(IC[i])

D={}
D['Cuba']=300
D['India']=60
r={}
r['Cuba']=0.75
r['India']=0.75

#4_pre.效用函数
def v(ww):
    return math.log(ww)

#4.投保意愿
def EV(country,j,L,C):
    if w[country][j]-L>0 and w[country][j]>0 and w[country][j]-IC[country]+C>0 and w[country][j]-IC[country]>0:
        EV_n=P[country]*v(w[country][j]-L)+(1-P[country])*v(w[country][j])
        EV_y=P[country]*v(w[country][j]-IC[country]+C)+(1-P[country])*v(w[country][j]-IC[country])
        if EV_y>EV_n:
            return 1
        return 0
    return 0

for i in range(len(countries)):
    SIS=0
    con=countries[i]
    for j in range(len(w[con])):
        L=w[con][j]/200+50
        #print(L)
        if L>D[con]:
            C=r[con]*(L-D[con])
        else:C=0
        #print(C)
        #print(EV(con,j,L,C))
        if  EV(con,j,L,C)!=0:
            SIS+=EV(con,j,L,C)*IC[con]-C
    print("the SIS of %s is %f"%(con,SIS))
    

# 敏感度分析函数
def sensitivity_analysis(param, values):
    results = []
    for value in values:
        if param == 'P':
            P['Cuba'], P['India'] = value, value
        elif param == 'a':
            a['Cuba'], a['India'] = value, value
        elif param == 'LC':
            LC['Cuba'], LC['India'] = value, value
        
        # Recalculate IC with updated parameters
        for i in countries:
            ic(i)
        
        SIS_results = []
        for con in countries:
            SIS = 0
            for j in range(len(w[con])):
                L = w[con][j] / 200 + 50
                if L > D[con]:
                    C = r[con] * (L - D[con])
                else:
                    C = 0
                if EV(con, j, L, C) != 0:
                    SIS += EV(con, j, L, C) * IC[con] - C
            SIS_results.append(SIS)
        results.append(SIS_results)
    return results
'''
# 参数和取值范围
param = 'P'  # 调整概率P
values = np.linspace(0.5, 2.0, 10)  # 从0.5到2.0等分10步

# 运行敏感度分析
results = sensitivity_analysis(param, values)

# 可视化结果
for i, con in enumerate(countries):
    plt.plot(values, [res[i] for res in results], label=con)
plt.title(f"Sensitivity Analysis for {param}")
plt.xlabel(f"{param} Values")
plt.ylabel("SIS")
plt.legend()
plt.show()
'''

# 对 IC0 进行敏感性分析
def sensitivity_analysis_IC0(values):
    results = []
    for value in values:
        IC0['Cuba'], IC0['India'] = value, value  # 调整 IC0
        # 重新计算保单保费 IC
        for i in countries:
            ic(i)
        
        SIS_results = []
        for con in countries:
            SIS = 0
            for j in range(len(w[con])):
                L = w[con][j] / 200 + 50
                if L > D[con]:
                    C = r[con] * (L - D[con])
                else:
                    C = 0
                if EV(con, j, L, C) != 0:
                    SIS += EV(con, j, L, C) * IC[con] - C
            SIS_results.append(SIS)
        results.append(SIS_results)
    return results


# 设置 IC0 的调整范围
IC0_values = np.linspace(100, 2000, 20)  # 在 100 到 2000 范围内取 20 个值

# 运行敏感性分析
IC0_results = sensitivity_analysis_IC0(IC0_values)

# 可视化结果
for i, con in enumerate(countries):
    plt.plot(IC0_values, [res[i] for res in IC0_results], label=con)
plt.title("Sensitivity Analysis for IC_0")
plt.xlabel("IC0 Values")
plt.ylabel("SIS")
plt.legend()
plt.grid()
plt.show()


# 单独敏感性分析函数
def single_sensitivity_analysis(param_name, values):
    results = []
    for value in values:
        # 调整参数
        if param_name == 'a':
            a['Cuba'], a['India'] = value, value
        elif param_name == 'D':
            D['Cuba'], D['India'] = value, value
        elif param_name == 'r':
            r['Cuba'], r['India'] = value, value
        
        # 重新计算保单保费 IC
        for i in countries:
            ic(i)
        
        # 计算 SIS
        SIS_results = []
        for con in countries:
            SIS = 0
            for j in range(len(w[con])):
                L = w[con][j] / 200 + 50
                if L > D[con]:
                    C = r[con] * (L - D[con])
                else:
                    C = 0
                if EV(con, j, L, C) != 0:
                    SIS += EV(con, j, L, C) * IC[con] - C
            SIS_results.append(SIS)
        results.append(SIS_results)
    return results

# 设置参数调整范围
a_values = np.linspace(0.4, 0.8, 10)   # a 调整范围
D_values = np.linspace(200, 400, 10)  # D 调整范围
r_values = np.linspace(0.5, 1.0, 10)  # r 调整范围

# 分别运行敏感性分析
a_results = single_sensitivity_analysis('a', a_values)
D_results = single_sensitivity_analysis('D', D_values)
r_results = single_sensitivity_analysis('r', r_values)

# 可视化敏感性分析结果
def plot_sensitivity_analysis(param_name, values, results):
    for con_idx, con in enumerate(countries):
        plt.plot(values, [res[con_idx] for res in results], label=con)
    plt.title(f"Sensitivity Analysis for {param_name}")
    plt.xlabel(f"{param_name} Values")
    plt.ylabel("SIS")
    plt.legend()
    plt.grid()
    plt.show()

# 绘制敏感性分析图
plot_sensitivity_analysis('a', a_values, a_results)
plot_sensitivity_analysis('D', D_values, D_results)
plot_sensitivity_analysis('r', r_values, r_results)
