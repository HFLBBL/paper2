import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 生成x和y的坐标
x = np.linspace(0, 200, 100)
y = np.linspace(0, 200, 100)
x, y = np.meshgrid(x, y)

# 计算z的值（新的表达式）
z = 0.5 * (1 - np.tanh(2 * (x - 20))) - 0.25 * (1 + np.tanh(2 * (x - 20))) * (np.tanh((x - 20)**2 + (y - 100)**2 - 100) - 1)

# 创建3D图
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 绘制图形
ax.plot_surface(x, y, z, cmap='viridis')

# 设置标签
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# 显示图形
plt.show()
