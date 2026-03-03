import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-11-05z-20-cell\L2-11-05z-20-cell_0.csv'  # 替换为你的文件路径

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\SSSS'  # 替换为你想要保存结果的文件夹路径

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
vmax_custom = 0.066   # 自定义颜色条的最大值

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['c'].values  # 替换为实际的F3列名

# 根据你的需求计算value=f(F3)
value = F3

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
plt.axis('on')

# 添加坐标轴标签
ax3.set_xlabel('X /μm')
ax3.set_ylabel('Y /μm')

# 绘制等高线图
# 颜色https://blog.csdn.net/Lee_Yu_Rui/article/details/107995652
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.gist_rainbow_r, vmin=vmin_custom, vmax=vmax_custom)

# 关闭坐标轴的刻度和刻度线
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# # 获取当前图的尺寸
# fig_height = fig.get_size_inches()[1]
# cbar_height = fig_height * 0.3  # 设置颜色条高度为图高度的0.3
 
# # 添加颜色条
# num_ticks = 5  # 颜色条上的刻度数量
# ticks = np.linspace(vmin_custom, vmax_custom, num_ticks)
# cbar_ax = fig.add_axes([1.05, 0.05, 0.05, cbar_height / fig_height])  # [left, bottom, width, height] 调整颜色条的位置和大小
# cbar = fig.colorbar(Q, cax=cbar_ax, ticks=ticks)
# cbar.set_ticklabels([f'{t:.3f}' for t in ticks])  # 格式化颜色条的刻度标签

# 保存图像至目标文件夹
# 获取文件名并去除扩展名
purename = os.path.splitext(os.path.basename(file_path))[0]
# 拼接目标文件夹路径和文件名
save_path = os.path.join(target_folder, purename + 'tu&cbar' + '-eta.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  #png且背景为透明
# save_path = os.path.join(target_folder, purename + 'tu&cbar' + '-eta.jpg')
# plt.savefig(save_path, dpi=dpi, bbox_inches='tight')                    #jpg且背景为白色 

# 关闭图形窗口（可选）
plt.close(fig)