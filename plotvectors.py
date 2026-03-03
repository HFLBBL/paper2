import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt

# 假设文件在一个目录中，并且按照data0.csv, data1.csv, ... 的格式命名
directory = r'D:\plan B\dataanl\csv\L2-20-10-Rcell'
files = sorted([f for f in os.listdir(directory) if f.startswith('L2-20-10-Rcell_')])

# 初始化一个列表来存储时间和数据
times = []
U_components = []
V_components = []

# 循环读取每个文件
for file in files:
    file_path = os.path.join(directory, file)
    data = pd.read_csv(file_path)
    
    # 假设时间数据在Time列
    time = data['Time'].iloc[0]  # 这里假设时间是一个标量，只取第一个值
    
    # 假设var列包含200x200的矩阵，需要转换为numpy数组
    var_matrix = data['c'].iloc[0].replace('[', '').replace(']', '').split(',')
    var_array = np.array(var_matrix).reshape((200, 200)).astype(float)
    
    # 将var矩阵转换为U和V分量（这里假设var存储的是速度矢量场，需要具体根据你的数据格式调整）
    # 通常，var可能存储的是(u, v)对，或者你需要根据物理背景进行转换
    # 这里只是一个示例，你可能需要根据实际情况调整
    U = var_array[:, :, 0]  # 假设U分量是第三维的第一个元素
    V = var_array[:, :, 1]  # 假设V分量是第三维的第二个元素
    
    # 将时间、U和V分量添加到列表中
    times.append(time)
    U_components.append(U)
    V_components.append(V)

# 注意：上面的代码假设var列直接存储了可以转换为(200, 200, 2)形状的numpy数组的速度矢量场。
# 这通常不是CSV文件的标准存储方式，你可能需要根据实际的数据格式进行调整。