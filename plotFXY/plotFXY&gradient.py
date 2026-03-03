import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定文件路径和目标文件夹
file_path = r'D:\plan B\dataanl\csv\L2-20-10-cell\L2-20-10-cell_467.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU4'

# 确保目标文件夹存在
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 参数设置
interpNum = 201
dpi = 500
x_min, x_max = 0, 200
y_min, y_max = 0, 200
vmin_custom, vmax_custom = 0, 0.12
min_eta, min_c, max_pot, min_dGdeta = 0, 0, 0, 0.0001
quiver_scale = 80  # 调整箭头长度
quiver_width = 0.004
quiver_headwidth = 1
quiver_headlength = 1
quiver_step = 3

# 读取数据
df = pd.read_csv(file_path)
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
F3 = df['c'].values
F4 = df['eta'].values
F5 = df['c'].values

# 创建插值网格
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)

# 对浓度场进行插值
value = F3
value1 = F4
value2 = F5
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
value_interp1 = interpolate.griddata((X, Y), value1, (xx, yy), method='cubic')
value_interp2 = interpolate.griddata((X, Y), value2, (xx, yy), method='cubic')
value_interp[np.isnan(value_interp)] = min_eta
value_interp1[np.isnan(value_interp1)] = min_eta
value_interp2[np.isnan(value_interp2)] = max_pot

# ====== 关键修改：梯度计算和箭头绘制 ======
# 1. 计算梯度（注意坐标轴顺序）
dz_dy, dz_dx = np.gradient(value_interp2)  # 注意：返回顺序是(行方向, 列方向)

# 2. 调整梯度方向以匹配物理空间
# 物理空间：x方向从左到右，y方向从下到上
# 数组空间：第一维是y（从上到下），第二维是x（从左到右）
dz_dx = -dz_dx  # 修正x方向梯度符号
dz_dy = -dz_dy  # 修正y方向梯度符号（因为图像坐标和数组坐标y方向相反）

# 3. 计算梯度幅值
magnitude = np.sqrt(dz_dx**2 + dz_dy**2)

# 4. 过滤小梯度（避免噪声区域显示箭头）
threshold = 0.01 * np.max(magnitude)  # 设置阈值
mask = magnitude > threshold

# 5. 归一化（保持方向但统一长度）
dz_dx_norm = dz_dx / (magnitude + 1e-10)
dz_dy_norm = dz_dy / (magnitude + 1e-10)

# 创建图形
fig, ax3 = plt.subplots(figsize=(10, 8))
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# 绘制浓度场
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.jet, 
                 vmin=vmin_custom, vmax=vmax_custom)

#口口口 关闭坐标轴的刻度和刻度线
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# 绘制梯度箭头（仅在有显著梯度的位置）
skip = (slice(None, None, quiver_step), slice(None, None, quiver_step))
ax3.quiver(xx[skip], yy[skip], dz_dx_norm[skip], dz_dy_norm[skip], 
        #    magnitude[skip],  # 用幅值着色
        #    cmap='Greys',      # 灰度色标
           color = 'black',    #直接指定为某色
           scale=quiver_scale, 
           width=quiver_width,
           headwidth=quiver_headwidth,
           headlength=quiver_headlength,
           minlength=0.1,
           alpha=0.7)

# 绘制y=100线（界面位置）
y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]
for i in y100_indices:
    valid_x = xx[i, ~np.isnan(value_interp1[i, :])]
    valid_values = value_interp1[i, ~np.isnan(value_interp1[i, :])]
    x_coords_to_plot = valid_x[valid_values < 0.1]
    if len(x_coords_to_plot) > 0:
        ax3.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 
                 'y--', dashes=[2, 2], lw=1.5)

# 添加比例尺
line_start_x = x_max - 60 
line_end_x = x_max - 10
line_y = y_min + 15
ax3.plot([line_start_x, line_end_x], [line_y, line_y], 'w-', lw=8)
ax3.text(line_start_x - 2, line_y + 24, '50 μm', 
         color='w', ha='left', va='top', fontsize=24)

# 添加颜色条
fig_height = fig.get_size_inches()[1]
cbar_height = fig_height * 0.65
num_ticks = 5
ticks = np.linspace(vmin_custom, vmax_custom, num_ticks)
cbar_ax = fig.add_axes([1.05, 0.12, 0.08, 0.8*cbar_height / fig_height])
cbar = fig.colorbar(Q, cax=cbar_ax, ticks=ticks)
cbar.set_ticklabels([f'{t:.2f}' for t in ticks])
cbar.ax.tick_params(labelsize=24)

# 保存图像
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'c' + '-gradient_c.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
plt.close(fig)