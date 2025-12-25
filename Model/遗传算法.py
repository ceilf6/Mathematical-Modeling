import random

# 遗传算法参数
POP_SIZE = 20    # 种群大小
GENES = 5        # 基因长度
CROSS_RATE = 0.8 # 交叉概率
MUTATION_RATE = 0.01 # 变异概率
GENERATIONS = 50  # 迭代次数

# 目标函数
def fitness(x):
    return x ** 2

# 二进制转整数
def binary_to_decimal(binary):
    return int("".join(map(str, binary)), 2)

# 初始化种群
def init_population():
    return [[random.randint(0, 1) for _ in range(GENES)] for _ in range(POP_SIZE)]

# 选择
def select(population):
    fitnesses = [fitness(binary_to_decimal(ind)) for ind in population]
    total_fitness = sum(fitnesses)
    probabilities = [f / total_fitness for f in fitnesses]
    return population[random.choices(range(POP_SIZE), probabilities)[0]]

# 交叉
def crossover(parent1, parent2):
    if random.random() < CROSS_RATE:
        point = random.randint(1, GENES - 1)
        return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]
    return parent1, parent2

# 变异
def mutate(individual):
    for i in range(GENES):
        if random.random() < MUTATION_RATE:
            individual[i] ^= 1  # Flip bit
    return individual

# 主算法
population = init_population()

for generation in range(GENERATIONS):
    new_population = []
    for _ in range(POP_SIZE // 2):
        # 选择两个父代
        parent1 = select(population)
        parent2 = select(population)
        # 交叉生成子代
        child1, child2 = crossover(parent1, parent2)
        # 变异
        new_population.append(mutate(child1))
        new_population.append(mutate(child2))
    population = new_population

# 输出最优解
best_individual = max(population, key=lambda ind: fitness(binary_to_decimal(ind)))
best_value = binary_to_decimal(best_individual)
print(f"最优解: {best_individual}, 对应值: {best_value}, 最大值: {fitness(best_value)}")
