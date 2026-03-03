import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 文件路径设置
file_path = r'D:\plan B\dataanl\csv\L2-20-10-cell\L2-20-10-cell_80.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\来不及命名图'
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

# 修改后的查找函数：选择Y最接近100的点
def find_global_farthest_point(data, xx, yy, threshold=0.5):
    mask = data >= threshold
    x_coords = xx[mask]
    y_coords = yy[mask]
    
    if len(x_coords) == 0:
        return None, None
    
    # 找到x坐标最大的所有点
    max_x = np.max(x_coords)
    candidates = (x_coords == max_x)
    
    # 在候选点中寻找Y最接近100的点
    y_candidates = y_coords[candidates]
    if len(y_candidates) == 0:
        return max_x, None
    
    # 计算与100的绝对距离并找到最小值索引
    distances = np.abs(y_candidates - 100)
    closest_idx = np.argmin(distances)
    return max_x, y_candidates[closest_idx]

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

# 标记最远点（使用最接近100的Y坐标）
if farthest_x is not None and farthest_y is not None:
    ax.scatter(farthest_x, farthest_y, s=150, c='lime', edgecolors='black',
               linewidths=2, zorder=10, alpha=0.8,
               label=f'Front (x={farthest_x:.1f}, y={farthest_y:.1f})')
    ax.legend(loc='upper right', framealpha=0.7)

# 保存图像（透明背景）
filename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, f'{filename}-closestY.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', pad_inches=0, transparent=True)
plt.close()

print(f"结果已保存至: {save_path}")
if farthest_x is not None and farthest_y is not None:
    print(f"最前端坐标: (x={farthest_x:.2f}, y={farthest_y:.2f})")
else:
    print("未找到eta≥0.5的点")