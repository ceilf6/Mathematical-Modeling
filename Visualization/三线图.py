import matplotlib.pyplot as plt
from matplotlib.table import Table

# 数据准备
columns = ["strategy", "economic", "sustainability"]
data = [
    ['Select suitable leasehold land', '-72💲to -214💲/(year * ha)', 'Evaluate the PH value and organic content of the land, so as to achieve long-term land security stability in the future'],
    ['Apply for policy support benefits', '+150💲to +40💲/(year * ha)', 'Based on the local government''s policy of supporting organic agriculture, apply for various subsidies from the government in each application period'],
    ['Build a purification system', '-6,000💲to -20,000💲/set', 'Analyze the local environmental pollution, including water pollution, pesticide residues, air pollution, purchase appropriate equipment to establish organic agriculture purification system, to ensure the long-term operation of organic agriculture pure'],
    ['Buy seeds for suitable crops', '-1💲to 2💲/bag', 'Before each planting period, the biological diversity, market demand, expected economic benefits and other aspects are investigated, and crops suitable for the local biological environment and market gaps are selected and seeds are purchased'],
    ['Promote products and build a sales system', '+10,000💲to -1000💲/year', 'According to the annual market situation of organic agriculture, we should carry out appropriate publicity, promote products as much as possible within the scope of risks we can bear, and build a mature sales system to obtain more profits']
]

# 创建图形和坐标轴
fig, ax = plt.subplots(figsize=(8, 4))  # 调整图表大小
ax.axis("off")  # 隐藏坐标轴

# 创建表格
table = Table(ax, bbox=[0, 0, 1, 1])  # 定义表格位置（左, 下, 宽, 高）

# 添加表头
for col_idx, col_name in enumerate(columns):
    table.add_cell(0, col_idx, width=1/len(columns), height=0.5, text=col_name,
                   loc='center', facecolor='lightgray', edgecolor='black')

# 添加数据行
for row_idx, row_data in enumerate(data, start=1):
    for col_idx, cell_data in enumerate(row_data):
        table.add_cell(row_idx, col_idx, width=1/len(columns), height=0.5, text=cell_data,
                       loc='center', facecolor='white', edgecolor='black')

# 调整行高
table.auto_set_font_size(False)
table.set_fontsize(10)

# 添加到图表
ax.add_table(table)

# 显示图表
plt.show()
