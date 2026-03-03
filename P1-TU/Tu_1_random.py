import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, BoundaryNorm
from matplotlib.cm import ScalarMappable
from matplotlib.colors import LightSource
import random

def generate_random_color():
    """生成随机亮色"""
    # 生成较亮的RGB值（每个通道在150-255之间）
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r/255, g/255, b/255)

def create_shiny_cmap(colors, name='shiny_cmap'):
    """创建带有光泽效果的颜色映射"""
    # 创建基础颜色映射
    cmap = LinearSegmentedColormap.from_list(name, colors)
    # 添加光泽效果 - 通过调整颜色亮度
    shiny_colors = []
    for color in colors:
        # 增加RGB值以创建高光效果
        shiny_color = tuple(min(1.0, c * 1.3) for c in color)
        shiny_colors.extend([color, shiny_color])
    
    # 创建新的颜色映射，包含光泽过渡
    return LinearSegmentedColormap.from_list(name, shiny_colors, N=256)

def process_file(file_path, target_folder, interpNum=201, dpi=500, 
                x_min=0, x_max=200, y_min=0, y_max=200, 
                vmin_custom=0, vmax_custom=1, iteration=1):
    """处理单个文件"""
    # 生成三种随机亮色
    color1 = generate_random_color()
    color2 = generate_random_color()
    color3 = generate_random_color()
    
    # 读取数据
    df = pd.read_csv(file_path)
    X = df['mesh_model_coordinates:0'].values
    Y = df['mesh_model_coordinates:1'].values
    F3 = df['eta'].values

    # 插值处理
    xx = np.linspace(x_min, x_max, interpNum)
    yy = np.linspace(y_min, y_max, interpNum)
    xx, yy = np.meshgrid(xx, yy)
    value_interp = interpolate.griddata((X, Y), F3, (xx, yy), method='cubic')
    value_interp = np.nan_to_num(value_interp, nan=vmin_custom)

    # 创建带有光泽效果的颜色映射
    colors_upper = [color1, color2]  # 上半部分颜色
    colors_lower = [color3, color2]  # 下半部分颜色
    
    cmap_upper = create_shiny_cmap(colors_upper, 'shiny_upper')
    cmap_lower = create_shiny_cmap(colors_lower, 'shiny_lower')

    # 创建图形
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect(1)
    plt.xlim(x_min, x_max)
    plt.ylim(y_min, y_max)

    # 去掉坐标轴刻度和标签
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xticklabels([])
    ax.set_yticklabels([])

    # 分区域绘制
    mask_upper = yy >= 100
    mask_lower = yy <= 100

    # 添加光照效果
    ls = LightSource(azdeg=315, altdeg=45)

    # 绘制上半部分（y>100）
    contour_upper = ax.contourf(
        xx, yy, np.where(mask_upper, value_interp, np.nan),
        levels=500, cmap=cmap_upper, vmin=vmin_custom, vmax=vmax_custom,
        alpha=0.9  # 增加透明度使光泽更明显
    )

    # 绘制下半部分（y<=100）
    contour_lower = ax.contourf(
        xx, yy, np.where(mask_lower, value_interp, np.nan),
        levels=500, cmap=cmap_lower, vmin=vmin_custom, vmax=vmax_custom,
        alpha=0.9  # 增加透明度使光泽更明显
    )

    # 创建新的离散颜色条
    num_colors = 3  # 离散颜色数量
    colors = [color1, color2, color3]
    cmap_new = ListedColormap(colors, name='custom_div')
    bounds = np.linspace(vmin_custom, vmax_custom, num_colors + 1)
    norm_new = BoundaryNorm(bounds, cmap_new.N)

    # 创建ScalarMappable对象
    sm = ScalarMappable(cmap=cmap_new, norm=norm_new)
    sm.set_array([])

    # 创建颜色条
    fig_height = fig.get_size_inches()[1]
    cbar_height = fig_height * 0.8
    cbar_ax = fig.add_axes([1.05, 0.12, 0.05, 0.8*cbar_height/fig_height])
    cbar = fig.colorbar(sm, cax=cbar_ax, ticks=np.linspace(vmin_custom, vmax_custom, num_colors))

    # 设置颜色条刻度标签为颜色值
    cbar.set_ticklabels([
        f"({int(colors[0][0]*255)}, {int(colors[0][1]*255)}, {int(colors[0][2]*255)})",
        f"({int(colors[1][0]*255)}, {int(colors[1][1]*255)}, {int(colors[1][2]*255)})",
        f"({int(colors[2][0]*255)}, {int(colors[2][1]*255)}, {int(colors[2][2]*255)})"
    ])
    for label in cbar.ax.get_yticklabels():
        label.set_fontsize(15)  # 调整颜色条刻度标签字体大小

    # 保存图像
    purename = os.path.splitext(os.path.basename(file_path))[0]
    save_path = os.path.join(target_folder, f'{purename}_Clin-pot_shiny_iter{iteration}.png')
    plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
    plt.close(fig)
    
    return colors  # 返回使用的颜色以便记录

def run_multiple_iterations(file_path, target_folder, iterations=10):
    """循环运行多次处理"""
    os.makedirs(target_folder, exist_ok=True)
    
    for i in range(1, iterations + 1):
        try:
            colors = process_file(file_path, target_folder, iteration=i)
            print(f"Iteration {i} completed with colors: {colors}")
        except Exception as e:
            print(f"Error in iteration {i}: {str(e)}")

# 示例用法
if __name__ == "__main__":
    # 设置文件路径和目标文件夹
    file_path = r'D:\plan B\dataanl\csv\L2-10-04-cell\L2-10-04-cell_500.csv'
    target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版'
    
    # 运行10次迭代
    run_multiple_iterations(file_path, target_folder, iterations=10)