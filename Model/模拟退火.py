import math
import random

def simulated_annealing(cities, temp, cooling_rate):
    # 计算路径长度
    def calculate_distance(path):
        distance = 0
        for i in range(len(path)):
            x1, y1 = cities[path[i]]
            x2, y2 = cities[path[(i+1) % len(path)]]
            distance += math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        return distance

    # 随机生成初始解
    current_solution = list(range(len(cities)))
    random.shuffle(current_solution)
    best_solution = current_solution[:]
    best_distance = calculate_distance(best_solution)

    while temp > 1:
        # 生成新解（随机交换两个城市）
        new_solution = current_solution[:]
        i, j = random.sample(range(len(cities)), 2)
        new_solution[i], new_solution[j] = new_solution[j], new_solution[i]

        # 计算新解的路径长度
        current_distance = calculate_distance(current_solution)
        new_distance = calculate_distance(new_solution)

        # 根据概率决定是否接受新解
        if new_distance < current_distance or random.random() < math.exp((current_distance - new_distance) / temp):
            current_solution = new_solution[:]
            if new_distance < best_distance:
                best_solution = new_solution[:]
                best_distance = new_distance

        # 降低温度
        temp *= cooling_rate

    return best_solution, best_distance

# 城市坐标
cities = [(0, 0), (1, 5), (5, 2), (8, 8), (7, 3)]
solution, distance = simulated_annealing(cities, temp=10000, cooling_rate=0.995)
print(f"最优路径: {solution}, 路径长度: {distance:.2f}")
