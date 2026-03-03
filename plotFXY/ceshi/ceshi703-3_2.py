import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-20-05-cell\L2-20-05-cell_480.csv'

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU3'

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 参数设置
interpNum = 201  # 插值数
dpi = 500        # 分辨率
x_min = 0
x_max = 200
y_min = 0
y_max = 200
x_cut = 150     # 要切割的X值

# 读取CSV数据
df = pd.read_csv(file_path)

# 提取数据列
X = df['mesh_model_coordinates:0'].values  # X坐标
Y = df['mesh_model_coordinates:1'].values  # Y坐标
F3 = df['c'].values                        # 浓度c
F4 = df['pot'].values                      # 电位pot

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)

# 对各个变量进行插值
F3_interp = interpolate.griddata((X, Y), F3, (xx, yy), method='cubic')
F4_interp = interpolate.griddata((X, Y), F4, (xx, yy), method='cubic')

# 找到最接近x_cut的索引
x_idx = np.argmin(np.abs(xx[0, :] - x_cut))

# 提取X=x_cut时的Y值和对应的插值结果
y_values = yy[:, x_idx]
F3_values = F3_interp[:, x_idx]
F4_values = F4_interp[:, x_idx]

# 去除NaN值
valid = ~np.isnan(y_values)
y_values = y_values[valid]
F3_values = F3_values[valid]
F4_values = F4_values[valid]

# 创建图形和第一个坐标轴
fig, ax1 = plt.subplots(figsize=(10, 6))

# 绘制第一条曲线(浓度c) - 使用左侧y轴
color = 'tab:blue'
ax1.set_xlabel('Y /μm', fontsize=12)
ax1.set_ylabel('C', color=color, fontsize=12)
line1, = ax1.plot(y_values, F3_values, color=color, linestyle='-', label='C', linewidth=2)
ax1.tick_params(axis='y', labelcolor=color)
ax1.set_xlim(y_min, y_max)
# 移除网格线
ax1.grid(False)

# 创建第二个坐标轴，共享x轴
ax2 = ax1.twinx()

# 绘制第二条曲线(电位pot) - 使用右侧y轴
color = 'tab:red'
ax2.set_ylabel('Pot', color=color, fontsize=12)
line2, = ax2.plot(y_values, F4_values, color=color, linestyle='--', label='Pot', linewidth=2)
ax2.tick_params(axis='y', labelcolor=color)
# 移除网格线
ax2.grid(False)

# 添加图例 - 放在坐标区域外右侧
fig.legend([line1, line2], ['C', 'Pot'], 
           loc='upper right', bbox_to_anchor=(1.15, 0.9), fontsize=12)

plt.title(f'Profiles at X = {x_cut} μm', fontsize=14)

# 调整布局，为图例留出空间
plt.tight_layout()
plt.subplots_adjust(right=0.85)  # 为右侧图例留出空间

# 保存图像
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + '_150profiles_dualaxis_noGrid.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight')

# 关闭图形
plt.close()

print(f"Profile plot saved to: {save_path}")