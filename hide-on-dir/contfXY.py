import matplotlib.pyplot as plt
import numpy as np
import os
from scipy import interpolate

# 获取path直接路径下的所有文件，并返回其列表
def getfile(path):
    files = os.listdir(path)
    list = []
    for file in files:
        f_name = str(file)
        tr = '\\'
        filename = path + tr + f_name
        list.append(filename)
    return list

if __name__ == '__main__':
    path = r'.\data'

    interpNum = 175
    interpNum2 = 175
    dpi = 500
    x_min = 1
    x_max = 200
    y_min = 1
    y_max = 200

    fileList = getfile(path)
    for file in fileList:
        purename = file[7:]
        print(file)
        data = np.loadtxt(file, dtype="double")
        X = data[:, 0]
        Y = data[:, 1]
        F1 = data[:, 2]
        F2 = data[:, 3]
        F3 = data[:, 4]
        # F4 = data[:, 5]
        # F5 = data[:, 6]
        value = F3 * 0.757

        # value = (F1**2+F2**2)**0.5 # Pin

        xx = np.linspace(x_min, x_max, interpNum)
        yy = np.linspace(y_min, y_max, interpNum2)

        xx, yy = np.meshgrid(xx, yy)
        points = np.transpose(np.vstack((X, Y)))
        value_interp = interpolate.griddata(points, value, (xx, yy), method='cubic')


        fig, ax3 = plt.subplots()
        ax3.set_aspect(1)
        plt.xlim(x_min, x_max)
        plt.ylim(y_min, y_max)
        plt.axis('on')
        # plt.axis('off')

        # Q = plt.contourf(xx, yy, value, 1000, cmap=plt.cm.jet)
        # Q = plt.contourf(xx, yy, value, 200, cmap=plt.cm.bwr)
        Q = plt.contourf(xx, yy, value_interp, 500, cmap=plt.cm.bwr)
        # colorbar手动设置： , vmin=-0.651, vmax=1.084
        plt.colorbar()

        # 施力点
        # syx = np.array(129)
        # syy = np.array(97)
        # ax3.scatter(syx, syy, s=5, c='black')

        plt.savefig(purename + 'con.jpg', dpi=dpi, bbox_inches='tight')
        plt.clf()