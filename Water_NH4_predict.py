import pandas as pd#导入pandas库，数据分析大师，命名为pd
import matplotlib.pyplot as plt#导入mathlotlip库和pyplot这个最常用的工具

# 解决中文显示小方块问题（你之前图里标题全是方块，加上这行就变汉字了）
plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置字体为黑体
plt.rcParams['axes.unicode_minus'] = False     # 解决负号显示问题

# 读取数据（保持你原来的读取方式）
file_path = 'PB_1996_2019_NH4.csv'#将文件命名为file_path，后续改成总磷也不会影响后面的逻辑
df = pd.read_csv(file_path, sep=';')#pandas库中的read_csv功能，阅读文件，文件分割是;这里也用;

# 转换日期格式（保持你原来的转换）
df['Date'] = pd.to_datetime(df['Date'], format='%d.%m.%Y', errors='coerce')#将文字格式转换成日期格式，同时格式转化为日、月、年，
#不然默认为月、日、年

# ==========================================
# 核心解决部分：筛选并排序
# ==========================================

# 1. 筛选：只选出 32 号监测站（污染最严重那个）
df_32 = df[df['ID_Station'] == 32]

# 2. 排序（关键步骤！）：按照 Date 列进行从小到大排序
df_32 = df_32.sort_values(by='Date')

# ==========================================
# 重新画图（和之前几乎一样，只是用排序后的 df_32 画）
# ==========================================
plt.figure(figsize=(12, 6))#准备一个宽12英寸，高6英寸的面板

# 用排好序的 df_32 数据画图
plt.plot(df_32['Date'], df_32['NH4'], label='32号站氨氮浓度', color='blue')#args：PyCharm自带标签，方便理解

# 添加红色的安全阈值线 (假设阈值是 0.5)
plt.axhline(y=0.5, color='red', linestyle='-.', label='安全阈值 (0.5)')#axhline一条贯穿线

# 加上网格，更专业
plt.grid(True, linestyle='--', alpha=0.5)#visible，PyCharm自带，这个表格是否可视化

# (接下来的 title, xlabel 等代码和之前一样)
plt.title('32号监测站 1996-2019年氨氮趋势分析')
plt.xlabel('年份')#X轴
plt.ylabel('NH4 浓度 (mg/L)')#Y轴
plt.legend()#label翻译官，这个不打，前面不显示，左上角那个

plt.tight_layout()#图纸美化
plt.show()#图纸显示