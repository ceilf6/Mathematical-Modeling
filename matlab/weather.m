% 清理环境
clear; clc; close all;

%% 1. 加载数据
% 假设文件名为 'weather_data.csv'，包含日期、气温（temp）、湿度（humidity）
% 文件内容示例：
% Date,Temp,Humidity
% 2023-01-01,15,70
% 2023-01-02,NaN,65
% ...
data = readtable('weather_data.csv');

%% 2. 数据处理
% 替换缺失值和异常值
% 假设异常值定义为：温度 < -10 或 > 50，湿度 < 0 或 > 100
data.Temp(data.Temp < -10 | data.Temp > 50) = NaN;
data.Humidity(data.Humidity < 0 | data.Humidity > 100) = NaN;

% 插值处理缺失值
data.Temp = fillmissing(data.Temp, 'linear');
data.Humidity = fillmissing(data.Humidity, 'linear');

%% 3. 数据分析
% 计算基本统计量
meanTemp = mean(data.Temp);
meanHumidity = mean(data.Humidity);
stdTemp = std(data.Temp);
stdHumidity = std(data.Humidity);

% 计算相关性
corrTempHumidity = corr(data.Temp, data.Humidity);

% 打印结果
fprintf('平均温度: %.2f°C\n', meanTemp);
fprintf('平均湿度: %.2f%%\n', meanHumidity);
fprintf('温度标准差: %.2f\n', stdTemp);
fprintf('湿度标准差: %.2f\n', stdHumidity);
fprintf('温度与湿度的相关系数: %.2f\n', corrTempHumidity);

%% 4. 数据可视化
% (a) 时间序列图
figure;
subplot(3, 1, 1);
plot(datetime(data.Date), data.Temp, '-o', 'DisplayName', '气温');
hold on;
plot(datetime(data.Date), data.Humidity, '-s', 'DisplayName', '湿度');
hold off;
xlabel('日期');
ylabel('值');
title('气温和湿度的时间序列');
legend;

% (b) 散点图
subplot(3, 1, 2);
scatter(data.Temp, data.Humidity, 'filled');
xlabel('气温 (°C)');
ylabel('湿度 (%)');
title('气温与湿度的散点图');
grid on;

% (c) 直方图
subplot(3, 1, 3);
histogram(data.Temp, 20, 'FaceColor', 'r', 'FaceAlpha', 0.7, 'DisplayName', '气温');
hold on;
histogram(data.Humidity, 20, 'FaceColor', 'b', 'FaceAlpha', 0.7, 'DisplayName', '湿度');
hold off;
xlabel('值');
ylabel('频数');
title('气温和湿度的分布直方图');
legend;

%% 保存结果
saveas(gcf, 'weather_analysis.png'); % 保存图表为图片