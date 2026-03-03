import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import interpolate
import os

# 指定你想要处理的文件的路径
file_path = r'D:\plan B\dataanl\csv\L2-11-05z-20-cell\L2-11-05z-20-cell_0.csv'  # 替换为你的文件路径

# 指定目标文件夹路径
target_folder = r'C:\Users\ALIENWARE\Desktop\SSSS\Tu2-dG_eta select colors'  # 替换为你想要保存结果的文件夹路径

# 确保目标文件夹存在，如果不存在则创建它
if not os.path.exists(target_folder):
    os.makedirs(target_folder)

# 其他参数设置
interpNum = 201
dpi = 500
x_min = 0
x_max = 200
y_min = 0
y_max = 200
vmin_custom = -3  # 自定义颜色条的最小值
vmax_custom = 1   # 自定义颜色条的最大值

# 读取CSV数据
df = pd.read_csv(file_path)  # 使用pandas读取CSV文件

# 假设CSV文件的列名与您的原始数据文件中的列名相同，或者您知道正确的列名
X = df['mesh_model_coordinates:0'].values  # 替换为实际的X列名
Y = df['mesh_model_coordinates:1'].values  # 替换为实际的Y列名
F3 = df['dG/deta'].values  # 替换为实际的F3列名
F4 = df['eta'].values
#  F3_clipped = np.clip(F3, None, -0.001)  # 使用np.clip将F3的值限制在负无穷到-0.001之间

# 根据你的需求计算value=f(F3)
value =  F3
value1 = F4

# 插值设置
xx = np.linspace(x_min, x_max, interpNum)
yy = np.linspace(y_min, y_max, interpNum)
xx, yy = np.meshgrid(xx, yy)
value_interp = interpolate.griddata((X, Y), value, (xx, yy), method='cubic')

# 去除NaN值（如果有的话），因为griddata可能会在某些点上返回NaN
value_interp[np.isnan(value_interp)] = vmin_custom

# 绘图设置
fig, ax3 = plt.subplots()
ax3.set_aspect(1)
plt.xlim(x_min, x_max)
plt.ylim(y_min, y_max)
 
# 添加坐标轴标签
ax3.set_xlabel('X /μm')
ax3.set_ylabel('Y /μm')
 
# # 绘制等高线图
# # 颜色https://blog.csdn.net/Lee_Yu_Rui/article/details/107995652
# Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.viridis, vmin=vmin_custom, vmax=vmax_custom)

# 定义 colormaps
colormaps = [plt.cm.viridis, plt.cm.plasma, plt.cm.inferno, plt.cm.magma, plt.cm.cividis, 
             plt.cm.Greys, plt.cm.Purples, plt.cm.Blues, plt.cm.Greens, plt.cm.Oranges, plt.cm.Reds,
             plt.cm.YlOrBr, plt.cm.YlOrRd, plt.cm.OrRd, plt.cm.PuRd, plt.cm.RdPu, plt.cm.BuPu,
             plt.cm.GnBu, plt.cm.PuBu, plt.cm.YlGnBu, plt.cm.PuBuGn, plt.cm.BuGn, plt.cm.YlGn,
             plt.cm.binary, plt.cm.gist_yarg, plt.cm.gist_gray, plt.cm.gray, plt.cm.bone, plt.cm.pink,
             plt.cm.spring, plt.cm.summer, plt.cm.autumn, plt.cm.winter, plt.cm.cool, plt.cm.Wistia,
             plt.cm.hot, plt.cm.afmhot, plt.cm.gist_heat, plt.cm.copper, 
             plt.cm.PiYG, plt.cm.PRGn, plt.cm.BrBG, plt.cm.PuOr, plt.cm.RdGy, plt.cm.RdBu, plt.cm.RdYlBu, 
             plt.cm.RdYlGn, plt.cm.Spectral, plt.cm.coolwarm, plt.cm.bwr, plt.cm.seismic, 
             plt.cm.Pastel1, plt.cm.Pastel2, plt.cm.Paired, plt.cm.Accent, plt.cm.Dark2, plt.cm.Set1,
             plt.cm.Set3, plt.cm.tab10, plt.cm.tab20, plt.cm.tab20b, plt.cm.tab20c, plt.cm.flag, 
             plt.cm.prism, plt.cm.ocean, plt.cm.gist_earth, plt.cm.terrain, plt.cm.gist_stern, 
             plt.cm.gnuplot, plt.cm.gnuplot2, plt.cm.CMRmap, plt.cm.cubehelix, plt.cm.brg, plt.cm.gist_rainbow, 
             plt.cm.rainbow, plt.cm.jet, plt.cm.turbo, plt.cm.nipy_spectral, plt.cm.gist_ncar]
 
for cmap in colormaps:
    # 创建一个新的图形
    fig = plt.figure()  # 重新赋值给fig，以便在需要时可以引用它
    
    # 使用 contourf 绘制图形
    Q = plt.contourf(xx, yy, value_interp, 500, cmap=cmap, vmin=vmin_custom, vmax=vmax_custom)
    
    # 构造保存文件的名称（基于 colormap 名称，替换空格为下划线）
    file_name = cmap.name.replace(" ", "_") + '.png'
    save_path = os.path.join(target_folder, file_name)
    
    # 保存图形到指定路径
    plt.savefig(save_path, dpi=dpi, bbox_inches='tight', facecolor='none')  # png且背景为透明
    
    # 关闭图形（这将关闭当前活动的图形窗口）
    plt.close(fig)  # 或者直接使用plt.close()，因为此时fig是当前活动的图形