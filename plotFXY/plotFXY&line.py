import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-11-05z-20\L2-11-05z-20_534.csv'  # 替换为你的文件路径

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\SSSS'  # 替换为你想要保存结果的文件夹路径

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 其他参数设置
interpNum = 201
dpi = 500
x_min = 0
x_max = 200
y_min = 0
y_max = 200

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['eta'].values  # 替换为实际的F3列名

# 根据你的需求计算value=f(F3)
value = F3

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
 
# 插值部分（确保与测试程序一致）
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
 
# 绘图部分（确保在绘制等高线图之后添加绘制虚线的代码）
fig, ax = plt.subplots()
ax.set_aspect(1)
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
 
# 绘制等高线图
Q = plt.contourf(xx, yy, value_interp, levels=500, cmap=plt.cm.bwr)
 
# 绘制y=100线
# 线型https://blog.csdn.net/Gou_Hailong/article/details/121787030
y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]  # 调整atol以适应你的数据
for i in y100_indices:
    valid_x = xx[i, ~np.isnan(value_interp[i, :])]
    valid_values = value_interp[i, ~np.isnan(value_interp[i, :])]
    x_coords_to_plot = valid_x[valid_values < 0.3]
    if len(x_coords_to_plot) > 0:
        ax.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 'y--', dashes=[6, 2] , lw=1.5)
 #                                              线型，虚线长度及间隔长度，线宽为1 ⬆

 # 获取当前图的尺寸
fig_height = fig.get_size_inches()[1]
cbar_height = fig_height * 0.3  # 设置颜色条高度为图高度的0.3
 
# 添加颜色条
num_ticks = 5  # 颜色条上的刻度数量
vmin_custom = 0  # 自定义颜色条的最小值
vmax_custom = 1   # 自定义颜色条的最大值
ticks = np.linspace(vmin_custom, vmax_custom, num_ticks)
cbar_ax = fig.add_axes([1.05, 0.05, 0.05, cbar_height / fig_height])  # [left, bottom, width, height] 调整颜色条的位置和大小
cbar = fig.colorbar(Q, cax=cbar_ax, ticks=ticks)
cbar.set_ticklabels([f'{t:.2f}' for t in ticks])  # 格式化颜色条的刻度标签

# 保存图像至目标文件夹
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'tu' + 'line' + '-eta.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明
 
# 关闭图形窗口（可选）
plt.close(fig)