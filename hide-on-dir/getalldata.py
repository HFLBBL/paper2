from netCDF4 import Dataset

import matplotlib.pyplot as plt
import numpy as np
import shutil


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


timestep = rootgrp.variables[('vals_nod_var1')]
# 直接访问某时间步长的数据
data = timestep[100].reshape(201, 201)
 
# 保存数据到CSV文件
savefile(data, filename + "dataOO_timestep100.csv")
shutil.move(filename + "dataOO_timestep100.csv", "C:\\Users\\ALIENWARE\\Desktop\\SSSS")
 
# 如果您想要生成并保存图像，可以取消注释以下代码
# myplot(200, 200, data, filename + "fig_timestep500.jpg")


# 遍历所有步数，保存数据，并作图
# for i in range(len(timestep)):
#     data = timestep[i].reshape(201,201)
#     savefile(data, filename + "data" +str(i) +".csv")
#     shutil.move(filename + "data" +str(i) +".csv","C:\\Users\\ALIENWARE\\Desktop\\")
#  myplot(200,200, data, filename + "fig" +str(i) +".jpg")


rootgrp.close()
