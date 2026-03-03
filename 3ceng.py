import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-40-20-cell\L2-40-20-cell_300.csv'

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\来不及命名图'

# 添加需处理文件夹路径和标记数
data_folder = r'D:\plan B\dataanl\csv\L&V&other'  # 需要处理的文件夹路径
marker_number = 402  # 标记数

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
vmin_custom = 0   # 自定义颜色条的最小值
vmax_custom = 1   # 自定义颜色条的最大值

# 步骤1：获取文件名中关键名称
base_name = os.path.basename(file_path)
purename, ext = os.path.splitext(base_name)
parts = purename.split('_')
main_part = parts[0]  # L2-40-20-cell
step_number = parts[1]  # 300

# 步骤2：找到格式为"md_L2-20-10-cell_402all.csv"的文件
md_file_name = f"md_{main_part}_{marker_number}all.csv"
md_file_path = os.path.join(data_folder, md_file_name)

# 步骤3：读取对应step的那一行数值
if os.path.exists(md_file_path):
    md_df = pd.read_csv(md_file_path)
    # 找到step为300的那一行
    target_row = md_df[md_df['step'] == int(step_number)]
    if not target_row.empty:
        L_x = target_row['L_x'].values[0]
        ave1 = target_row['ave1'].values[0]
        ave2 = target_row['ave2'].values[0]
    else:
        raise ValueError(f"No row found with step={step_number} in {md_file_path}")
else:
    raise FileNotFoundError(f"File not found: {md_file_path}")

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['eta'].values  # 替换为实际的F3列名
F4 = df['eta'].values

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

# 创建图形，现在有两个子图
fig, (ax3, ax4) = plt.subplots(1, 2, figsize=(12, 6))

# 第一个子图（原始图）
ax3.set_aspect(1)
ax3.set_xlim(x_min, x_max)
ax3.set_ylim(y_min, y_max)
ax3.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax3.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# 绘制第一个等高线图
Q = ax3.contourf(xx, yy, value_interp, 500, cmap=plt.cm.bwr, vmin=vmin_custom, vmax=vmax_custom)

# 绘制y=100线
y100_indices = np.where(np.isclose(yy, 100, atol=0.2))[0]
for i in y100_indices:
    valid_x = xx[i, ~np.isnan(value_interp1[i, :])]
    valid_values = value_interp1[i, ~np.isnan(value_interp1[i, :])]
    x_coords_to_plot = valid_x[valid_values < 0.1]
    if len(x_coords_to_plot) > 0:
        ax3.plot(x_coords_to_plot, np.full_like(x_coords_to_plot, 100), 'y--', dashes=[2, 2], lw=1.5)

# 添加白色长条和标注
line_start_x = x_max - 60 
line_end_x = x_max - 10
line_y = y_min + 15
ax3.plot([line_start_x, line_end_x], [line_y, line_y], 'w-', linewidth=6)
text_x = line_start_x + 10
text_y = line_y + 12 
ax3.text(text_x, text_y, '50 μm', color='w', ha='left', va='top', fontsize=15)

# 第二个子图（新增的等高线图）
ax4.set_aspect(1)
ax4.set_xlim(x_min, x_max)
ax4.set_ylim(y_min, y_max)
ax4.xaxis.set_tick_params(which='both', size=0, labelsize=0)
ax4.yaxis.set_tick_params(which='both', size=0, labelsize=0)

# 创建空数组用于绘制
contour_data = np.zeros_like(xx)

# 根据新要求绘制：
# 1. 在纵坐标0-80处，以x=ave2为分界线，左1右0
# 2. 在纵坐标80-120处，以x=L_x为分界线，左1右0
# 3. 在纵坐标120-200处，以x=ave1为分界线，左1右0
for i in range(interpNum):
    for j in range(interpNum):
        if y_min <= yy[i,j] <= 80:  # 0-80区域
            if xx[i,j] <= ave2:    # 以ave2为分界线
                contour_data[i,j] = 1
            else:
                contour_data[i,j] = 0
        elif 80 < yy[i,j] <= 120:  # 80-120区域
            if xx[i,j] <= L_x:     # 以L_x为分界线
                contour_data[i,j] = 1
            else:
                contour_data[i,j] = 0
        elif 120 < yy[i,j] <= y_max:  # 120-200区域
            if xx[i,j] <= ave1:     # 以ave1为分界线
                contour_data[i,j] = 1
            else:
                contour_data[i,j] = 0

# 绘制第二个等高线图
ax4.contourf(xx, yy, contour_data, levels=[-0.5, 0.5, 1.5], cmap=plt.cm.bwr, vmin=vmin_custom, vmax=vmax_custom)

# 添加分割线
ax4.axhline(y=80, color='k', linestyle='--', linewidth=1)
ax4.axhline(y=120, color='k', linestyle='--', linewidth=1)
ax4.axvline(x=ave2, ymin=0, ymax=80/y_max, color='k', linestyle='--', linewidth=1)
ax4.axvline(x=L_x, ymin=80/y_max, ymax=120/y_max, color='k', linestyle='--', linewidth=1)
ax4.axvline(x=ave1, ymin=120/y_max, ymax=1, color='k', linestyle='--', linewidth=1)

# 保存图像至目标文件夹
save_path = os.path.join(target_folder, purename + 'Clin' + '-pot.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明

# 关闭图形窗口（可选）
plt.close(fig)