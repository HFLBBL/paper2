import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-20-10-cell\L2-20-10-cell_200.csv'  #176

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\来不及命名图'

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 其他参数设置
interpNum = 201  #插值数
dpi = 500        #分辨率相关
x_min = 0
x_max = 200
y_min = 0
y_max = 200
vmin_custom = 0   # 自定义颜色条的最小值
vmax_custom = 0.08   # 自定义颜色条的最大值

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['c'].values  # 替换为实际的F3列名
F4 = df['eta'].values
# F3_clipped = np.clip(F3, None, -0.001)  # 使用np.clip将F3的值限制在负无穷到-0.001之间

# 根据你的需求计算value=f(F3)
# value = np.log10(-F3_clipped)
value = F3
value1 = F4

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
value_interp1 = interpolate.griddata((X, Y), value1, (xx, yy), method='cubic')

# 去除NaN值（如果有的话），因为griddata可能会在某些点上返回NaN
value_interp[np.isnan(value_interp)] = vmin_custom
value_interp1[np.isnan(value_interp1)] = vmin_custom

# 绘图设置
fig, ax3 = plt.subplots()
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)
 
# # 添加坐标轴标签
# ax3.set_xlabel('X /μm')
# ax3.set_ylabel('Y /μm')
 
# 绘制等高线图
# 颜色https://blog.csdn.net/Lee_Yu_Rui/article/details/107995652
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.prism, vmin=vmin_custom, vmax=vmax_custom)

# 标记指定坐标的点
specified_x = 31  # 替换为你想要的x坐标
specified_y = 108  # 替换为你想要的y坐标
ax3.scatter(specified_x, specified_y, s=150, c='green', edgecolors='black',
            linewidths=2, zorder=10, alpha=0.6,
            label=f'Specified Point (x={specified_x}, y={specified_y})')
ax3.legend(loc='upper right', framealpha=0.5)
 
#口口口 关闭坐标轴的刻度和刻度线
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# #口口口绘制y=100线
# # 线型https://blog.csdn.net/Gou_Hailong/article/details/121787030
# y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]  # 调整atol以适应你的数据
# for i in y100_indices:
#     valid_x = xx[i, ~np.isnan(value_interp1[i, :])]
#     valid_values = value_interp1[i, ~np.isnan(value_interp1[i, :])]
#     x_coords_to_plot = valid_x[valid_values < 0.1]
#     if len(x_coords_to_plot) > 0:
#         ax3.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 'y--', dashes=[2, 2] , lw=1.5)
# #                                              线型，虚线长度及间隔长度，线宽 ⬆

# #口口口 添加颜色条
# # 获取当前图的尺寸
# fig_height = fig.get_size_inches()[1]
# cbar_height = fig_height * 0.8  # 设置颜色条高度为图高度的0.3
# num_ticks = 5  # 颜色条上的刻度数量
# ticks = np.linspace(vmin_custom, vmax_custom, num_ticks)
# cbar_ax = fig.add_axes([1.05, 0.12, 0.1, 0.8*cbar_height / fig_height])  # [left, bottom, width, height] 调整颜色条的位置和大小
# cbar = fig.colorbar(Q, cax=cbar_ax, ticks=ticks)
# cbar.set_ticklabels([f'{t:.3f}' for t in ticks])  # 格式化颜色条的刻度标签
 
# #口口口 添加一条水平的白色长条（50个横坐标单位长度）
# # 计算长条的起始和结束x坐标
# line_start_x = x_max - 60 
# line_end_x = x_max - 10
# line_y = y_min + 15 # 将长条放置在y轴的95%位置（接近底部，但留有余地）
 
# # 绘制水平线段
# ax3.plot([line_start_x, line_end_x], [line_y, line_y], 'w-', linewidth=6)  # 白色线段，线宽为4
 
# # 在线段旁边添加文本标注“50 μm”
# text_x = line_start_x + 10
# text_y = line_y + 12 
# ax3.text(text_x, text_y, '50 μm', color='w', ha='left', va='top', fontsize=15) 
 
# 保存图像至目标文件夹
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'c' + '-l.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明
 
# 关闭图形窗口（可选）
plt.close(fig)