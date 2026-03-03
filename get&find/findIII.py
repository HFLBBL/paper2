import pandas as pd
import os

# 设置文件路径和输出文件
input_dir = 'D:/plan B/dataanl/L1/csvs/L2-11-05-20-zb'  # 替换为你的.csv文件所在的目录
output_file = 'L2-11-05-20-zb-down.csv'

# 初始化输出列表
output_list = []

# 遍历所有.csv文件
for i in range(555):  # 文件名从0到551，所以这里遍历552个文件
    file_name = f'L2-11-05-20-zb-down_{i}.csv'  # 生成文件名，如L1-01-_0.csv, L1-01-_1.csv等
    file_path = os.path.join(input_dir, file_name)
    
    try:
        # 读取CSV文件
        df = pd.read_csv(file_path)
        
        # 打印列名，确认列名是否正确
        print(f"Columns in {file_name}: {df.columns}")
        
        # 找到第一个eta小于0.5的行索引
        mask = df['eta'] < 0.5
        idx_eta1 = mask.idxmax()  # 第一个True的索引，即第一个eta小于0.5的行
        
        # 获取eta0和eta1
        eta0 = df.loc[idx_eta1 - 1, 'eta']
        eta1 = df.loc[idx_eta1, 'eta']
        
        # 判断哪个更接近0.5，并记为eta3
        if abs(eta0 - 0.5) < abs(eta1 - 0.5):
            eta3 = eta0
            row = df.loc[idx_eta1 - 1]
        else:
            eta3 = eta1
            row = df.loc[idx_eta1]
        
        # 提取所需的输出数据
        output_data = {
            'Time': row['Time'],
            'Points:0': row['Points:0']  # 这里将列名改为 'Points:0'
        }
        
        # 添加到输出列表
        output_list.append(output_data)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except KeyError as e:
        print(f"Key error in file {file_name}: {e}")

# 创建输出DataFrame
output_df = pd.DataFrame(output_list)

# 写入输出文件
output_df.to_csv(output_file, index=False, header=['T', 'down'])

print(f"Output has been written to {output_file}")
