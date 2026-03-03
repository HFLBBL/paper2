import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os
from matplotlib.ticker import LogLocator  # 使用LogLocator进行对数刻度
from matplotlib.colors import LogNorm

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-11-05z-20-cell\L2-11-05z-20-cell_0.csv'

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\SSSS'

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 其他参数设置
interpNum = 201  # 插值数
dpi = 500        # 分辨率相关
x_min = 0
x_max = 200
y_min = 0
y_max = 200
vmin_custom = 0.01   # 自定义颜色条的最小值
vmax_custom = 10      # 自定义颜色条的最大值

# 读取CSV数据
df = pd.read_csv(file_path)

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
F3 = df['dG/deta'].values
F4 = df['eta'].values

# 根据你的需求计算value=f(F3)
value = -F3
value1 = F4

# 替换零和负数为非常小的正数
value[value <= 0] = vmin_custom / 10
value1[value1 <= 0] = vmin_custom / 10

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
value_interp1 = interpolate.griddata((X, Y), value1, (xx, yy), method='cubic')

# 去除NaN值
value_interp[np.isnan(value_interp)] = vmin_custom
value_interp1[np.isnan(value_interp1)] = vmin_custom

# 绘图设置
fig, ax3 = plt.subplots()
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# 添加坐标轴标签
ax3.set_xlabel('X /μm')
ax3.set_ylabel('Y /μm')

# 使用LogNorm对颜色条进行对数归一化
norm = LogNorm(vmin=vmin_custom, vmax=vmax_custom)

# 绘制等高线图
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.jet, norm=norm)

# 绘制y=100线
y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]  # 调整atol以适应你的数据
for i in y100_indices:
    valid_x = xx[i, ~np.isnan(value_interp1[i, :])]
    valid_values = value_interp1[i, ~np.isnan(value_interp1[i, :])]
    x_coords_to_plot = valid_x[valid_values < 0.1]
    if len(x_coords_to_plot) > 0:
        ax3.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 'y--', dashes=[2, 2], lw=1.5)

# 获取当前图的尺寸
fig_height = fig.get_size_inches()[1]
cbar_height = fig_height * 0.3  # 设置颜色条高度为图高度的0.3

# 添加颜色条
cbar_ax = fig.add_axes([1.05, 0.05, 0.05, cbar_height / fig_height])  # 调整颜色条的位置
cbar = fig.colorbar(Q, cax=cbar_ax)

# 使用LogLocator设置对数刻度
locator = LogLocator(base=10.0)  # 设置对数底数为10
ticks = locator.tick_values(vmin_custom, vmax_custom)  # 获取刻度值

# 设置颜色条的刻度和标签
cbar.set_ticks(ticks)  # 通过Colorbar对象设置刻度
cbar.set_ticklabels([f'{t:.3g}' for t in ticks])  # 设置颜色条的刻度标签


# 保存图像至目标文件夹
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'Y' + '-dG_eta.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明

# 关闭图形窗口
plt.close(fig)
