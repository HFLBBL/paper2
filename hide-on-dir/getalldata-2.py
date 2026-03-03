from netCDF4 import Dataset
import matplotlib.pyplot as plt
import numpy as np
import shutil
import os


def myplot(nx, ny, data, filename):
    x = np.arange(0, nx, 1)
    y = np.arange(0, ny, 1)
    X, Y = np.meshgrid(x, y)
    Z = data.reshape(X.shape)

    fig1, ax2 = plt.subplots(layout='constrained')
    CS = ax2.contourf(X, Y, Z, 10, cmap=plt.cm.bone)

    ax2.set_title('Nonsense (3 masked regions)')
    ax2.set_xlabel('word length anomaly')
    ax2.set_ylabel('sentence length anomaly')

    # Make a colorbar for the ContourSet returned by the contourf call.
    cbar = fig1.colorbar(CS)
    cbar.ax.set_ylabel('verbosity coefficient')
    plt.savefig(filename)
    plt.close()


def savefile(matrix, filename):
    np.savetxt(filename, matrix, delimiter=",", newline="\n")
    #np.savetxt(filename, matrix, delimiter=" ", newline=" ")

filename = "D:/plan B/Theta/layer-1/input-L1-01-20-DZ_other.e"
rootgrp = Dataset(filename, "r")
# print(rootgrp.dimensions)
# print(rootgrp.variables)
# print(rootgrp)

# 'vals_nod_var1' eta
# 'vals_nod_var2' pot
# 'vals_nod_var2' w

# 'vals_elem_var1eb1' G
# 'vals_elem_var2eb1' c
# 'vals_elem_var3eb1' dG/deta
# 'vals_elem_var4eb1' dG/dpot
# 'vals_elem_var5eb1' dG/dw
 
# 直接访问某时间步长的数据
timestep = rootgrp.variables[('vals_nod_var1')]
data = timestep[100].reshape(201, 201)
 
# 修改第二行的数据，使其与第三行相同
data[1, :] = data[2, :]
 
# 准备保存CSV文件的路径和名称
csv_filename = os.path.basename(filename) + "dataOOOO_timestep100.csv"
csv_path = os.path.join("C:\\Users\\ALIENWARE\\Desktop\\SSSS", csv_filename)
 
# 确保目标文件夹存在
os.makedirs(os.path.dirname(csv_path), exist_ok=True)
 
# 保存数据到CSV文件，这次使用包含命名行的new_data
savefile(data, csv_path)
# 注意：由于我们已经直接保存到了最终位置，所以不需要再使用shutil.move
 
rootgrp.close()