import pandas as pd

# 读取 Excel 文件
file_path = 'India_Floods_Inventory.csv'
df = pd.read_csv(file_path)

# 必须要先更改时间列为日期时间格式
df['Start Date'] = pd.to_datetime(df['Start Date'], format='%Y-%m-%d',errors='coerce')

# 检查是否有无法解析的日期
if df['Start Date'].isnull().any():
    print("以下日期无法解析：")
    print(df[df['Start Date'].isnull()])

# 提取年份并统计每年的数据行数
year_counts = df['Start Date'].dt.year.value_counts().sort_index()
'''
# 打印结果
print(year_counts)
'''
result_df=year_counts.reset_index()
result_df.columns=['Year','Count']

output_path='India_flood.xlsx'
result_df.to_excel(output_path,index=False)

print("已保存到%s"%(output_path))
