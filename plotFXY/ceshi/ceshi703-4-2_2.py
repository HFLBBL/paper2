import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 基础路径设置
base_path = r'D:\plan B\dataanl\csv\L2-20-10-cell\L2-20-10-cell_{}.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU4'
# numbers = [0, 80, 100, 200, 300, 450]  # 需要处理的编号列表
numbers = [0, 100, 300, 450]  # 需要处理的编号列表

# 通用参数设置
interpNum = 201
dpi = 500
x_min, x_max = 0, 200
y_min, y_max = 0, 200
vmin_c, vmax_c = 0, 0.08  # c值的显示范围
eta_threshold = 0.5        # 最远点判断阈值
os.makedirs(target_folder, exist_ok=True)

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


# def find_global_farthest_point(data, xx, yy, threshold=0.5):
#     """查找eta≥0.5区域的最远端（优先选择Y接近100的坐标）"""
#     mask = data >= threshold
#     x_coords = xx[mask]
#     y_coords = yy[mask]
    
#     if len(x_coords) == 0:
#         return None, None
    
#     max_x = np.max(x_coords)
#     candidates_mask = x_coords == max_x
#     candidates_y = y_coords[candidates_mask]
    
#     # 计算与Y=100的距离，找到最接近的坐标
#     target_y = 100
#     closest_idx = np.argmin(np.abs(candidates_y - target_y))
#     closest_y = candidates_y[closest_idx]
    
#     return max_x, closest_y

for number in numbers:
    # 构建文件路径
    file_path = base_path.format(number)
    if not os.path.exists(file_path):
        print(f"文件 {file_path} 不存在，跳过")
        continue

    # 读取数据
    try:
        df = pd.read_csv(file_path)
        X = df['mesh_model_coordinates:0'].values
        Y = df['mesh_model_coordinates:1'].values
        c_values = df['c'].values
        eta_values = df['eta'].values
    except Exception as e:
        print(f"读取文件 {file_path} 出错: {str(e)}")
        continue

    # 创建插值网格
    xx = np.linspace(x_min, x_max, interpNum)
    yy = np.linspace(y_min, y_max, interpNum)
    xx, yy = np.meshgrid(xx, yy)

    # 处理eta数据
    eta_interp = interpolate.griddata((X, Y), eta_values, (xx, yy), method='cubic')
    eta_interp[np.isnan(eta_interp)] = 0  # 填充NaN值
    farthest_x, farthest_y = find_global_farthest_point(eta_interp, xx, yy, eta_threshold)

    # 处理c数据
    c_interp = interpolate.griddata((X, Y), c_values, (xx, yy), method='cubic')
    c_interp[np.isnan(c_interp)] = vmin_c  # 填充NaN值

    # 创建画布
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_aspect(1)
    plt.xlim(x_min, x_max)
    plt.ylim(y_min, y_max)
    
    # 移除坐标轴和边框
    ax.axis('off')
    fig.patch.set_visible(False)
    ax.patch.set_visible(False)

    # 绘制c分布
    contour = plt.contourf(xx, yy, c_interp, 500, 
                          cmap=plt.cm.gist_rainbow, 
                          vmin=vmin_c, vmax=vmax_c)

    # 绘制y=100参考线（基于eta<0.1的区域）
    y100_mask = np.isclose(yy, 100, atol=0.2)
    for row in np.unique(np.where(y100_mask)[0]):
        x_coords = xx[row, ~np.isnan(eta_interp[row])]
        eta_values = eta_interp[row, ~np.isnan(eta_interp[row])]
        plot_x = x_coords[eta_values < 0.1]
        if len(plot_x) > 0:
            ax.plot(plot_x, np.full_like(plot_x, 100), 
                    'y--', dashes=[2, 2], lw=1.5)

    # 标记最远点
    if farthest_x is not None:
        ax.scatter(farthest_x, farthest_y, s=150, c='gold', 
                   edgecolors='black', linewidths=2, zorder=10, alpha=0.3,
                   label=f'({farthest_x:.1f}, {farthest_y:.1f})')
        legend = ax.legend(loc='upper right', framealpha=0.5, prop={'size': 24})
        # 调整图例边框以适应大字体
        legend.get_frame().set_linewidth(2)  # 加粗边框线

    # 保存结果
    filename = os.path.splitext(os.path.basename(file_path))[0]
    save_path = os.path.join(target_folder, f'{filename}-c-T5.png')
    plt.savefig(save_path, dpi=dpi, bbox_inches='tight', 
                pad_inches=0, transparent=True)
    plt.close()

    print(f"已处理: {os.path.basename(file_path)} → {os.path.basename(save_path)}")
    if farthest_x is not None:
        print(f"最前端坐标: ({farthest_x:.1f}, {farthest_y:.1f})")

print("所有文件处理完成！")