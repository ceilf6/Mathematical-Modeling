import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# 读取 Excel 数据
file_path = "India.xlsx"  # 替换为你的文件路径
df = pd.read_excel(file_path)

# 确保数据有 'year' 和 'count' 两列
df.rename(columns={'Year': 'ds', 'Count': 'y'}, inplace=True)
df['ds'] = pd.to_datetime(df['ds'], format='%Y')


# 初始化 Prophet 模型
model = Prophet()

# 拟合数据
model.fit(df)

# 预测未来 20 年
future = model.make_future_dataframe(periods=20, freq='Y')
forecast = model.predict(future)

# 绘制预测结果（更改颜色）
fig, ax = plt.subplots(figsize=(12, 6))


x='#DA6D00'
d='#FA7F6F'
j='#FFBE7A'


# 原始数据点
ax.plot(df['ds'], df['y'], 'o', label='Historical Data', color=d)

# 预测数据
ax.plot(forecast['ds'], forecast['yhat'], '-', label='Forecast', color=x)

# 预测上下界
ax.fill_between(
    forecast['ds'], 
    forecast['yhat_lower'], 
    forecast['yhat_upper'], 
    color=j, 
    alpha=0.2, 
    label='Confidence Interval'
)
'''
# 设置 y 轴从 0 开始
ax.set_ylim(bottom=0)
'''
# 设置 x 轴范围贯穿整个图表
ax.set_xlim(forecast['ds'].min(), forecast['ds'].max())

# 图形设置
ax.set_title('India', fontsize=16)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Count', fontsize=12)
ax.legend()
ax.grid(True)

# 显示图形
plt.show()
