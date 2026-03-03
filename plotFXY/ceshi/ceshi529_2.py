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
# 修改1: 定义新的绘图区域范围
x_min, x_max = 130, 190
y_min, y_max = 70, 130
vmin_custom, vmax_custom = -0.2, 0
min_eta, min_c, max_pot, min_dGdeta = 0, 0, 0, 0.0001
quiver_scale = 40
quiver_width = 0.004
quiver_headwidth = 1
quiver_headlength = 2
quiver_step = 3

# 读取数据
df = pd.read_csv(file_path)
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
F3 = df['pot'].values
F4 = df['eta'].values
F5 = df['pot'].values

# 创建插值网格
xx_full = np.linspace(0, 200, interpNum)  # 保持原始网格范围
yy_full = np.linspace(0, 200, interpNum)
xx_full, yy_full = np.meshgrid(xx_full, yy_full)

# 对浓度场进行插值
value = F3
value1 = F4
value2 = F5
value_interp = interpolate.griddata((X, Y), value, (xx_full, yy_full), method='cubic')
value_interp1 = interpolate.griddata((X, Y), value1, (xx_full, yy_full), method='cubic')
value_interp2 = interpolate.griddata((X, Y), value2, (xx_full, yy_full), method='cubic')
value_interp[np.isnan(value_interp)] = min_eta
value_interp1[np.isnan(value_interp1)] = min_eta
value_interp2[np.isnan(value_interp2)] = max_pot

# ====== 区域切片 ======
# 修改2: 创建新区域的切片索引
x_mask = (xx_full[0] >= x_min) & (xx_full[0] <= x_max)
y_mask = (yy_full[:, 0] >= y_min) & (yy_full[:, 0] <= y_max)

# 修改3: 提取子区域数据
xx = xx_full[y_mask, :][:, x_mask]
yy = yy_full[y_mask, :][:, x_mask]
value_interp = value_interp[y_mask, :][:, x_mask]
value_interp1 = value_interp1[y_mask, :][:, x_mask]
value_interp2 = value_interp2[y_mask, :][:, x_mask]

# ====== 计算梯度 ======
dz_dy, dz_dx = np.gradient(value_interp2)
dz_dx = -dz_dx
dz_dy = -dz_dy
magnitude = np.sqrt(dz_dx**2 + dz_dy**2)
threshold = 0.01 * np.max(magnitude)
mask = magnitude > threshold
dz_dx_norm = dz_dx / (magnitude + 1e-10)
dz_dy_norm = dz_dy / (magnitude + 1e-10)

# 创建图形
fig, ax3 = plt.subplots(figsize=(10, 8))
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# 绘制浓度场
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.rainbow, 
                 vmin=vmin_custom, vmax=vmax_custom)

# 关闭坐标轴
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# 绘制梯度箭头
skip = (slice(None, None, quiver_step), slice(None, None, quiver_step))
ax3.quiver(xx[skip], yy[skip], dz_dx_norm[skip], dz_dy_norm[skip], 
           color='black',
           scale=quiver_scale, 
           width=quiver_width,
           headwidth=quiver_headwidth,
           headlength=quiver_headlength,
           minlength=0.1,
           alpha=0.7)

# 绘制y=100线（界面位置）
y100_indices = np.where(np.isclose(yy[:, 0], 100, atol=0.2))[0]
if len(y100_indices) > 0:
    row_index = y100_indices[0]
    valid_mask = value_interp1[row_index, :] < 0.1
    x_coords_to_plot = xx[row_index, valid_mask]
    if len(x_coords_to_plot) > 0:
        ax3.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 
                 'y--', dashes=[2, 2], lw=1.5)

# 修改5: 更新保存文件名
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + 'pot' + '-gradient_pot_subregion.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
plt.close(fig)