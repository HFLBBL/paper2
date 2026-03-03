import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 读取 CSV 文件
data = pd.read_csv(r'D:\plan B\dataanl\csv\L2-11-05z-20-cell\L2-11-05z-20-cell_534.csv')  # 替换为你的文件路径

# 提取数据
x = data['mesh_model_coordinates:0'].values
y = data['mesh_model_coordinates:1'].values
eta = data['eta'].values
c = data['c'].values
dG_deta = data['dG/deta'].values

# 将数据重新网格化为 2D 数组
# 假设数据是规则的网格（201x201）
nx = len(np.unique(x))  # x 方向的点数
ny = len(np.unique(y))  # y 方向的点数

# 重塑为 2D 网格
x_grid = x.reshape(ny, nx)
y_grid = y.reshape(ny, nx)
eta_grid = eta.reshape(ny, nx)
c_grid = c.reshape(ny, nx)
dG_deta_grid = dG_deta.reshape(ny, nx)

# 计算 eta 的梯度
dy, dx = np.gradient(eta_grid)

# 绘制箭头图
plt.figure(figsize=(10, 8))

# 绘制 dG/deta 的背景热图
plt.imshow(dG_deta_grid, extent=[x.min(), x.max(), y.min(), y.max()], 
           cmap='viridis', origin='lower', alpha=0.8)
plt.colorbar(label='dG/deta')

# 绘制 eta 的流动方向箭头图
# 下采样箭头以避免过于密集
skip = 1  # 每隔 10 个点绘制一个箭头
plt.quiver(x_grid[::skip, ::skip], y_grid[::skip, ::skip], 
           dx[::skip, ::skip], dy[::skip, ::skip], 
           scale=20, color='red', width=0.002)

# 叠加 eta 的等高线图
plt.contour(x_grid, y_grid, eta_grid, levels=20, colors='white', alpha=0.5)

# 添加标题和标签
plt.title('Flow Direction of eta (∇eta) with dG/deta Background')
plt.xlabel('X')
plt.ylabel('Y')

# 显示图像
plt.show()