import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定文件路径和目标文件夹
file_path = r'D:\plan B\dataanl\csv\L2-20-05-cell\L2-20-05-cell_480.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU6'

# 确保目标文件夹存在
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 参数设置
interpNum = 201
dpi = 500
x_min, x_max = 0, 200
y_min, y_max = 0, 200
vmin_custom, vmax_custom = 0, 0.08
min_eta, min_c = 0, 0

# 读取CSV数据
df = pd.read_csv(file_path)
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
F3 = df['c'].values
F4 = df['eta'].values

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), F3, (xx, yy), method='cubic')
value_interp1 = interpolate.griddata((X, Y), F4, (xx, yy), method='cubic')

# 处理NaN值
value_interp[np.isnan(value_interp)] = min_c
value_interp1[np.isnan(value_interp1)] = min_eta

# ==================== 第一部分：绘制等高线图 ====================
fig1, ax1 = plt.subplots(figsize=(8, 6))
ax1.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)

# 绘制等高线图
Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.jet, 
                 vmin=vmin_custom, vmax=vmax_custom)

# 添加颜色条
cbar = plt.colorbar(Q, shrink=0.8, aspect=10)
cbar.set_label('c', fontsize=12)

# 关闭坐标轴刻度
ax1.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax1.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# 定义要绘制的y值和对应的颜色 - 黄色改为黑色
y_values = [15, 80, 100, 115, 140, 185]
colors = ['red', 'green', 'black', 'blue', 'orange', 'purple']  # 黄色改为黑色
dash_patterns = [[2, 2], [4, 2], [2, 2], [4, 2], [2, 2], [4, 2]]

# 存储折线图数据
line_data = []

# 绘制所有水平线并收集数据
for i, (y_val, color, dashes) in enumerate(zip(y_values, colors, dash_patterns)):
    # 找到最接近目标y值的行索引
    indices = np.where(np.isclose(yy[:, 0], y_val, atol=0.5))[0]
    if len(indices) > 0:
        row_idx = indices[0]
        # 提取该行的x坐标和eta值
        row_x = xx[row_idx, :]
        row_eta = value_interp1[row_idx, :]
        
        # 找到eta<0.1的位置
        mask = row_eta < 0.1
        x_coords_to_plot = row_x[mask]
        
        if len(x_coords_to_plot) > 0:
            # 绘制线段
            ax1.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, y_val), 
                     color=color, linestyle='--', dashes=dashes, linewidth=1.5,
                     label=f'y={y_val}')
            
            # 收集整条水平线的数据（从x=0开始）
            c_values = value_interp[row_idx, :]
            line_data.append({
                'y_value': y_val,
                'x_coords': row_x,  # 使用整条水平线的x坐标
                'c_values': c_values,  # 使用整条水平线的c值
                'color': color
            })

# 添加图例
ax1.legend(loc='upper right', fontsize=8)

# 保存等高线图
purename = os.path.splitext(os.path.basename(file_path))[0]
contour_save_path = os.path.join(target_folder, purename + 'C' + '-lines.png')
plt.savefig(contour_save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
plt.close(fig1)

# ==================== 第二部分：绘制c-x折线图（整条水平线） ====================
if line_data:  # 确保有数据可绘制
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    
    # 设置透明背景
    fig2.patch.set_alpha(0.0)
    ax2.patch.set_alpha(0.0)
    
    # 绘制每条折线（整条水平线）
    for data in line_data:
        ax2.plot(data['x_coords'], data['c_values'], 
                 color=data['color'], 
                 linewidth=2,
                 label=f'y = {data["y_value"]}')
    
    # 设置图表属性
    ax2.set_xlabel('X Coordinate', fontsize=12)
    ax2.set_ylabel('c Value', fontsize=12)
    ax2.set_title('c Values Along Horizontal Lines (Full Length)', fontsize=14)
    
    # 关闭网格线
    ax2.grid(False)
    
    ax2.legend(fontsize=10)
    ax2.set_xlim(x_min, x_max)  # 确保x轴范围完整
    
    # 保存折线图（背景透明）
    curve_save_path = os.path.join(target_folder, purename + 'C' + '-curves-full.png')
    plt.savefig(curve_save_path, dpi=dpi, bbox_inches='tight', transparent=True)
    plt.close(fig2)
else:
    print("No valid data found for plotting c-x curves.")