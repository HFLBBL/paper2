import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 文件路径设置
file_path = r'D:\plan B\dataanl\csv\L2-20-10-cell\L2-20-10-cell_0.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU4'
os.makedirs(target_folder, exist_ok=True)

# 参数设置
interpNum = 201
dpi = 500
x_min, x_max = 0, 200
y_min, y_max = 0, 200
vmin_custom, vmax_custom = 0, 1

# 读取数据
df = pd.read_csv(file_path)
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
eta_values = df['eta'].values

# 插值
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
eta_interp = interpolate.griddata((X, Y), eta_values, (xx, yy), method='cubic')
eta_interp[np.isnan(eta_interp)] = vmin_custom

# 查找全局最远点（修改为计算y坐标平均值）
def find_global_farthest_point(data, xx, yy, threshold=0.5):
    mask = data >= threshold
    x_coords = xx[mask]
    y_coords = yy[mask]
    
    if len(x_coords) == 0:
        return None, None
    
    # 找到x坐标最大的所有点
    max_x = np.max(x_coords)
    candidates = np.where(x_coords == max_x)[0]
    
    # 计算这些点的y坐标平均值
    avg_y = np.mean(y_coords[candidates])
    return max_x, avg_y

# 查找最远点
farthest_x, farthest_y = find_global_farthest_point(eta_interp, xx, yy)

# 创建图形（无边框无坐标轴）
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# 移除坐标轴和边框
ax.axis('off')
fig.patch.set_visible(False)
ax.patch.set_visible(False)

# 绘制eta分布
contour = plt.contourf(xx, yy, eta_interp, 500, cmap=plt.cm.bwr, vmin=vmin_custom, vmax=vmax_custom)

# 绘制y=100线上的特殊点
y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]
for i in y100_indices:
    valid_x = xx[i, ~np.isnan(eta_interp[i, :])]
    valid_values = eta_interp[i, ~np.isnan(eta_interp[i, :])]
    x_coords_to_plot = valid_x[valid_values < 0.1]
    if len(x_coords_to_plot) > 0:
        ax.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 'y--', dashes=[2, 2], lw=1.5)

# 标记最远点（使用y坐标平均值）
if farthest_x is not None:
    ax.scatter(farthest_x, farthest_y, s=150, c='green', edgecolors='black',
               linewidths=2, zorder=10, alpha=0.6,
               label=f'({farthest_x:.1f}, {farthest_y:.1f})')
    # 修改图例字体大小和边框
    legend = ax.legend(loc='upper right', framealpha=0.5, prop={'size': 24})
    # 调整图例边框以适应大字体
    legend.get_frame().set_linewidth(2)  # 加粗边框线
    

# 保存图像（透明背景）
filename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, f'{filename}-farthest_point_avgY.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', pad_inches=0, transparent=True)
plt.close()

print(f"结果已保存至: {save_path}")
if farthest_x is not None:
    print(f"全局最远点坐标: (x={farthest_x:.2f}, y_avg={farthest_y:.2f})")
else:
    print("未找到eta≥0.5的点")