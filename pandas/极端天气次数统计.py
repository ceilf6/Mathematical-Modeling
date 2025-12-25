import pandas as pd

# 读取Excel文件
df = pd.read_csv('1900_2021_DISASTERS.xlsx - emdat data.csv')

# 按Year和Country进行分组，并统计每组的数量
grouped = df.groupby(['Year', 'Country']).size().reset_index(name='Count')

# 筛选出Country为'Cuba'和'India'的数据
filtered = grouped[grouped['Country'].isin(['Cuba', 'India'])]

# 输出结果到Excel文件
filtered.to_excel('output_file.xlsx', index=False)

print("Cuba和India的结果已成功输出到output_file.xlsx")
