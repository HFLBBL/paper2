import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 原始参数设置
file_path = r'D:\plan B\dataanl\csv\L2-20-05-cell\L2-20-05-cell_233.csv'
target_folder = r'C:\Users\ALIENWARE\Desktop\待选图片修正版\TU3\颜色选择'
interpNum = 201
dpi = 500
x_min, x_max, y_min, y_max = 0, 200, 0, 200
vmin_custom, vmax_custom = -4, 1

# 确保目标文件夹存在
os.makedirs(target_folder, exist_ok=True)

# 数据预处理
df = pd.read_csv(file_path)
X = df['mesh_model_coordinates:0'].values
Y = df['mesh_model_coordinates:1'].values
F3 = df['dG/deta'].values
F4 = df['eta'].values
F3_clipped = np.clip(F3, None, -0.001)
value = np.log10(-F3_clipped)
value1 = F4

# 插值处理
xx, yy = np.meshgrid(np.linspace(x_min, x_max, interpNum), 
                    np.linspace(y_min, y_max, interpNum))
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')
value_interp1 = interpolate.griddata((X, Y), value1, (xx, yy), method='cubic')
value_interp[np.isnan(value_interp)] = vmin_custom
value_interp1[np.isnan(value_interp1)] = vmin_custom

purename = os.path.splitext(os.path.basename(file_path))[0]

# 颜色条列表
colormaps = [
    plt.cm.viridis, plt.cm.plasma, plt.cm.inferno, plt.cm.magma, plt.cm.cividis,
    plt.cm.Greys, plt.cm.Purples, plt.cm.Blues, plt.cm.Greens, plt.cm.Oranges,
    plt.cm.Reds, plt.cm.YlOrBr, plt.cm.YlOrRd, plt.cm.OrRd, plt.cm.PuRd,
    plt.cm.RdPu, plt.cm.BuPu, plt.cm.GnBu, plt.cm.PuBu, plt.cm.YlGnBu,
    plt.cm.PuBuGn, plt.cm.BuGn, plt.cm.YlGn, plt.cm.binary, plt.cm.gist_yarg,
    plt.cm.gist_gray, plt.cm.gray, plt.cm.bone, plt.cm.pink, plt.cm.spring,
    plt.cm.summer, plt.cm.autumn, plt.cm.winter, plt.cm.cool, plt.cm.Wistia,
    plt.cm.hot, plt.cm.afmhot, plt.cm.gist_heat, plt.cm.copper, plt.cm.PiYG,
    plt.cm.PRGn, plt.cm.BrBG, plt.cm.PuOr, plt.cm.RdGy, plt.cm.RdBu,
    plt.cm.RdYlBu, plt.cm.RdYlGn, plt.cm.Spectral, plt.cm.coolwarm, plt.cm.bwr,
    plt.cm.seismic, plt.cm.Pastel1, plt.cm.Pastel2, plt.cm.Paired, plt.cm.Accent,
    plt.cm.Dark2, plt.cm.Set1, plt.cm.Set3, plt.cm.tab10, plt.cm.tab20,
    plt.cm.tab20b, plt.cm.tab20c, plt.cm.flag, plt.cm.prism, plt.cm.ocean,
    plt.cm.gist_earth, plt.cm.terrain, plt.cm.gist_stern, plt.cm.gnuplot,
    plt.cm.gnuplot2, plt.cm.CMRmap, plt.cm.cubehelix, plt.cm.brg,
    plt.cm.gist_rainbow, plt.cm.rainbow, plt.cm.jet, plt.cm.turbo,
    plt.cm.nipy_spectral, plt.cm.gist_ncar
]

# 遍历所有颜色条生成图像
for cmap in colormaps:
    fig, ax = plt.subplots()
    ax.set_aspect(1)
    plt.xlim(x_min, x_max)
    plt.ylim(y_min, y_max)
    
    # 绘制等高线
    levels = np.linspace(vmin_custom, vmax_custom, 500)  # 显式定义层级范围
    contour = ax.contourf(xx, yy, value_interp, levels=levels, cmap=cmap)
    
    # 关闭坐标轴
    ax.xaxis.set_tick_params(which='both', size=0, labelsize=0)
    ax.yaxis.set_tick_params(which='both', size=0, labelsize=0)
    
    # 绘制y=100线
    y_line = 100
    tol = 0.2
    indices = np.where(np.abs(yy - y_line) <= tol)
    unique_rows = np.unique(indices[0])
    for row in unique_rows:
        mask = ~np.isnan(value_interp1[row, :])
        valid_x = xx[row, mask]
        valid_eta = value_interp1[row, mask]
        x_to_plot = valid_x[valid_eta < 0.1]
        if x_to_plot.size > 0:
            ax.plot(x_to_plot, [y_line]*len(x_to_plot), 
                   'y--', dashes=[2,2], lw=1.5)
    
    # 添加颜色条
    fig_height = fig.get_size_inches()[1]
    cbar_ax = fig.add_axes([1.05, 0.12, 0.08, 0.52])
    cbar = fig.colorbar(contour, cax=cbar_ax, 
                       ticks=np.linspace(vmin_custom, vmax_custom, 5))
    cbar.set_ticklabels([f"{t:.2f}" for t in np.linspace(vmin_custom, vmax_custom, 5)])
    cbar.ax.tick_params(labelsize=24)
    
    # 添加比例尺
    scale_length = 50  # 单位：μm
    line_x_start = x_max - 60
    line_x_end = x_max - 10
    line_y_pos = y_min + 15
    ax.plot([line_x_start, line_x_end], [line_y_pos, line_y_pos], 
           'w-', lw=8)
    ax.text(line_x_start-2, line_y_pos+24, f'{scale_length} μm', 
           color='w', fontsize=24, va='top')
    
    # 保存文件
    save_path = os.path.join(target_folder, f"{purename}_DF_{cmap.name}.png")
    plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')
    plt.close()

print("所有颜色条图像生成完成！")