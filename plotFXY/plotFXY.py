import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-11-05z-20\L2-11-05z-20_0.csv'  # 替换为你的文件路径

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\SSSS\select colors'  # 替换为你想要保存结果的文件夹路径

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 其他参数设置
interpNum = 200
dpi = 500
x_min = 0
x_max = 200
y_min = 0
y_max = 200
vmin_custom = 0  # 自定义颜色条的最小值
vmax_custom = 1   # 自定义颜色条的最大值

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['j'].values  # 替换为实际的F3列名

# 根据你的需求计算value=f(F3)
value = 1 - F3

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')

# 去除NaN值（如果有的话），因为griddata可能会在某些点上返回NaN
value_interp[np.isnan(value_interp)] = vmin_custom

# 绘图设置
fig, ax3 = plt.subplots()
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)
 
# 添加坐标轴标签
ax3.set_xlabel('X /μm')
ax3.set_ylabel('Y /μm')
 
# 绘制等高线图
# 颜色https://blog.csdn.net/Lee_Yu_Rui/article/details/107995652
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.viridis, vmin=vmin_custom, vmax=vmax_custom)
 
# 关闭坐标轴的刻度和刻度线
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)
 
# # 添加一条水平的白色长条（50个横坐标单位长度）
# # 计算长条的起始和结束x坐标
# line_start_x = x_max - 60 
# line_end_x = x_max - 10
# line_y = y_min + 10 # 将长条放置在y轴的95%位置（接近底部，但留有余地）
 
# # 绘制水平线段
# ax3.plot([line_start_x, line_end_x], [line_y, line_y], 'w-', linewidth=4)  # 白色线段，线宽为2
 
# # 在线段旁边添加文本标注“50μm”
# text_x = line_start_x + 10
# text_y = line_y + 12 
# ax3.text(text_x, text_y, '50 μm', color='w', ha='left', va='top', fontsize=12) 
 
# 保存图像至目标文件夹
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'j' + '-eta.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明
 
# 关闭图形窗口（可选）
plt.close(fig)