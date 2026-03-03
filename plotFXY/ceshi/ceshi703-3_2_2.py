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
x_cut = 145     # 要切割的X值

# 读取CSV数据
df = pd.read_csv(file_path)

# 提取数据列
X = df['mesh_model_coordinates:0'].values  # X坐标
Y = df['mesh_model_coordinates:1'].values  # Y坐标
F3 = df['c'].values                        # 浓度c
F4 = df['pot'].values                      # 电位pot
F5 = df['dG/deta'].values                  # dG/deta

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)

# 对各个变量进行插值
F3_interp = interpolate.griddata((X, Y), F3, (xx, yy), method='cubic')
F4_interp = interpolate.griddata((X, Y), F4, (xx, yy), method='cubic')
F5_interp = interpolate.griddata((X, Y), F5, (xx, yy), method='cubic')

# 找到最接近x_cut的索引
x_idx = np.argmin(np.abs(xx[0, :] - x_cut))

# 提取X=x_cut时的Y值和对应的插值结果
y_values = yy[:, x_idx]
F3_values = F3_interp[:, x_idx]
F4_values = F4_interp[:, x_idx]
F5_values = F5_interp[:, x_idx]

# 去除NaN值
valid = ~np.isnan(y_values)
y_values = y_values[valid]
F3_values = F3_values[valid]
F4_values = F4_values[valid]
F5_values = F5_values[valid]

# 创建图形和第一个坐标轴
fig, ax1 = plt.subplots(figsize=(12, 6))  # 增加图形宽度以适应三个图例

# 绘制第一条曲线(浓度c) - 使用左侧y轴
color1 = 'tab:blue'
ax1.set_xlabel('Y /μm', fontsize=24)
ax1.tick_params(axis='x', labelsize=24)  # 增大 x 轴刻度
ax1.set_ylabel('C', color=color1, fontsize=24)
line1, = ax1.plot(y_values, F3_values, color=color1, linestyle='-', label='C', linewidth=2)
ax1.tick_params(axis='y', labelcolor=color1, labelsize=24)
ax1.set_xlim(y_min, y_max)
ax1.grid(False)

# 创建第二个坐标轴，共享x轴 - 与右边框重合
ax2 = ax1.twinx()
color2 = 'tab:red'
ax2.set_ylabel('Pot', color=color2, fontsize=24)
line2, = ax2.plot(y_values, F4_values, color=color2, linestyle='--', label='Pot', linewidth=2)
ax2.tick_params(axis='y', labelcolor=color2, labelsize=24)
ax2.grid(False)

# 创建第三个坐标轴，共享x轴
ax3 = ax1.twinx()

# 绘制第三条曲线(dG/deta) - 使用最右侧y轴
color3 = 'tab:green'
# 将第三个y轴向右偏移更多
ax3.spines['right'].set_position(('outward', 130))
ax3.set_ylabel('Driving force', color=color3, fontsize=24)
line3, = ax3.plot(y_values, F5_values, color=color3, linestyle=':', label='Driving force', linewidth=2)
ax3.tick_params(axis='y', labelcolor=color3, labelsize=24)
ax3.grid(False)

# # 添加图例 - 放在坐标区域外右侧
# fig.legend([line1, line2, line3], ['C', 'Pot', 'Driving force'], 
#            loc='upper right', bbox_to_anchor=(1.25, 0.9), fontsize=12)
plt.title(f'data at X = {x_cut} μm', fontsize=24, color=color2)

# # 调整布局，为图例留出更多空间
# plt.tight_layout()
# plt.subplots_adjust(right=0.75)  # 为右侧图例留出更多空间

# 保存图像
purename = os.path.splitext(os.path.basename(file_path))[0]
save_path = os.path.join(target_folder, purename + '_145profiles_tripleAxis.png')
plt.savefig(save_path, dpi=dpi, bbox_inches='tight')

# 关闭图形
plt.close()

print(f"Profile plot saved to: {save_path}")