'''
from deap import base, creator, tools, algorithms

# 定义遗传算法相关参数和适应度函数
def evaluate(individual):
    # 使用模型计算生态系统稳定性
    # 根据不同的农业管理策略（如农药使用量、作物类型等）
    # 返回一个适应度值
    pass
'''

import numpy as np

# 适应度函数
def fitness_function(x):
    return -(x**2 - 3*x + 4)  # 注意负号，适应度越高越好

# 初始化种群
def initialize_population(pop_size, x_min, x_max):
    return np.random.uniform(x_min, x_max, pop_size)

# 选择
def select(population, fitness, num_parents):
    parents = np.zeros(num_parents)
    for i in range(num_parents):
        idx = np.random.choice(len(population), size=2, replace=False)
        parents[i] = population[idx[0]] if fitness[idx[0]] > fitness[idx[1]] else population[idx[1]]
    return parents

# 交叉
def crossover(parents, offspring_size):
    offspring = np.zeros(offspring_size)
    for i in range(offspring_size):
        p1, p2 = np.random.choice(parents, 2, replace=False)
        alpha = np.random.uniform(0, 1)  # 权重
        offspring[i] = alpha * p1 + (1 - alpha) * p2
    return offspring

# 变异
def mutate(offspring, mutation_rate, x_min, x_max):
    for i in range(len(offspring)):
        if np.random.rand() < mutation_rate:
            offspring[i] += np.random.uniform(-1, 1)
            offspring[i] = np.clip(offspring[i], x_min, x_max)  # 保证范围
    return offspring

# 主函数
def genetic_algorithm(pop_size, generations, x_min, x_max, mutation_rate):
    population = initialize_population(pop_size, x_min, x_max)
    for generation in range(generations):
        fitness = fitness_function(population)
        parents = select(population, fitness, pop_size // 2)
        offspring = crossover(parents, pop_size - len(parents))
        offspring = mutate(offspring, mutation_rate, x_min, x_max)
        population = np.concatenate([parents, offspring])
        best_fit = np.max(fitness)
        best_individual = population[np.argmax(fitness)]
        print(f"Generation {generation}: Best Fitness = {best_fit}, Best Individual = {best_individual}")
    return best_individual

# 参数设置
best_solution = genetic_algorithm(pop_size=20, generations=50, x_min=-10, x_max=10, mutation_rate=0.1)
print(f"Best Solution: {best_solution}")
