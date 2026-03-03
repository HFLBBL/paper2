import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os
from matplotlib.colors import LinearSegmentedColormap, ListedColormap, BoundaryNorm
from matplotlib.cm import ScalarMappable
from matplotlib.colors import LightSource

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

def plot_with_custom_colors(file_path, target_folder, interpNum=201, dpi=500, 
                          x_min=0, x_max=200, y_min=0, y_max=200, 
                          vmin_custom=0, vmax_custom=1,
                          color1= (0, 0, 107/255),  # 右上
                          color2= (1, 0, 0),  # 左
                          color3= (65/255, 62/255, 133/255)):   # 右下
    """使用指定的三个颜色绘制图片"""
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
    num_colors = 2  # 离散颜色数量
    colors = [color3, color1]
    cmap_new = ListedColormap(colors, name='custom_div')
    bounds = np.linspace(vmin_custom, vmax_custom, num_colors + 1)
    norm_new = BoundaryNorm(bounds, cmap_new.N)

    # 创建ScalarMappable对象
    sm = ScalarMappable(cmap=cmap_new, norm=norm_new)
    sm.set_array([])

    # 创建颜色条
    fig_height = fig.get_size_inches()[1]
    cbar_height = fig_height * 0.65
    cbar_ax = fig.add_axes([1.0, 0.2, 0.08, 0.8*cbar_height / fig_height])  # [left, bottom, width, height] 调整颜色条的位置和大小
    cbar = fig.colorbar(sm, cax=cbar_ax, ticks=np.linspace(vmin_custom, vmax_custom, num_colors))

    # 设置颜色条刻度标签为颜色值
    cbar.set_ticklabels([
        f"D2 = 0.4",
        f"D1 = 1.0"
    ])
    for label in cbar.ax.get_yticklabels():
        label.set_fontsize(24)  # 调整颜色条刻度标签字体大小

    # 保存图像
    purename = os.path.splitext(os.path.basename(file_path))[0]
    save_path = os.path.join(target_folder, f'{purename}_T1_N1.png')
    plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
    plt.close(fig)
    
    print(f"Image saved with colors: {color1}, {color2}, {color3}")

# 示例用法
if __name__ == "__main__":
    # 设置文件路径和目标文件夹
    file_path = r'D:\plan B\dataanl\csv\L2-10-04-cell\L2-10-04-cell_519.csv'
    target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU1'
    
    # 定义三个颜色 (RGB格式，值在0-1之间)
    custom_color1= (0, 0, 128/255)  # 右上
    custom_color2= (1, 0, 0)  # 左
    custom_color3= (1/255, 53/255, 101/255)  # 右下

    # 使用自定义颜色绘制图片
    plot_with_custom_colors(
        file_path, 
        target_folder,
        color1=custom_color1,
        color2=custom_color2,
        color3=custom_color3
    )