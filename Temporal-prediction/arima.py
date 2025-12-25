import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt

# 读取Excel文件
file_path = "natural-disasters.xlsx"  # 替换为你的文件路径
df = pd.read_excel(file_path)

# 将 'year' 设置为索引（时间序列要求索引为时间类型）
df.set_index('Year', inplace=True)

'''
# 绘制时间序列图
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Count'], marker='o', label='Original Data')
plt.title('Time Series Data')
plt.xlabel('Year')
plt.ylabel('Count')
plt.legend()
plt.show()
'''

# 拟合 ARIMA 模型（参数可以调整）
model = ARIMA(df['Disasters'], order=(1, 1, 0))  # order=(p, d, q) 参数
model_fit = model.fit()

# 打印模型摘要
print(model_fit.summary())

# 预测未来 5 年
forecast = model_fit.forecast(steps=100)
print("预测结果：")
print(forecast)

# 可视化预测结果
plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Disasters'], label='Original Data')
forecast_years = range(df.index[-1] + 1, df.index[-1] + 1 + len(forecast))
plt.plot(forecast_years, forecast, label='Forecast', color='orange', marker='o')
plt.title('Time Series Forecast')
plt.xlabel('Year')
plt.ylabel('Count')
plt.legend()
plt.show()
