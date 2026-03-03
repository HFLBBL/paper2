import os
import pandas as pd
import matplotlib.pyplot as plt

def read_and_plot(folder_path, file_prefix, file_numbers, font_size=12):
    """
    读取指定编号的CSV文件，并绘制 分割处 和 枝晶最长 时的 c-x 折线图。

    :param folder_path: 文件夹路径
    :param file_prefix: 文件名前缀
    :param file_numbers: 需要读取的文件编号列表
    :param font_size: 字体大小
    """
    # 设置全局字体属性
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["font.size"] = font_size
    plt.rcParams["font.weight"] = "bold"

    for number in file_numbers:
        file_name = f"{file_prefix}_{number}.csv"
        file_path = os.path.join(folder_path, file_name)

        if not os.path.exists(file_path):
            print(f"文件 {file_name} 不存在，跳过。")
            continue

        try:
            # 读取 CSV 文件
            data = pd.read_csv(file_path)

            # 检查必要的列是否存在
            if not {'Time', 'mesh_model_coordinates:0', 'mesh_model_coordinates:1', 'pot', 'eta'}.issubset(data.columns):
                print(f"文件 {file_name} 缺少必要列，跳过。")
                continue

            # 获取 Time 列的唯一值作为图例名的一部分
            time_value = int(data['Time'].iloc[0])

            # 筛选 y=100 的数据
            y_100_data = data[data['mesh_model_coordinates:1'] == 100]

            # 筛选 eta >= 0.5 且 x 最大的数据对应的 y 值
            eta_filtered_data = data[data['eta'] >= 0.5]
            if eta_filtered_data.empty:
                print(f"文件 {file_name} 中没有 eta >= 0.5 的数据，跳过。")
                continue

            y1 = eta_filtered_data.loc[eta_filtered_data['mesh_model_coordinates:0'].idxmax(), 'mesh_model_coordinates:1']

            # 筛选 y=Y1 的数据
            y1_data = data[data['mesh_model_coordinates:1'] == y1]

            # 绘制 c1-x 折线图 (y=100)
            if not y_100_data.empty:
                plt.plot(y_100_data['mesh_model_coordinates:0'], y_100_data['pot'], label=f"T = {time_value} (y=100)", linestyle='-')

            # 绘制 c1-x 折线图 (y=Y1)
            if not y1_data.empty:
                plt.plot(y1_data['mesh_model_coordinates:0'], y1_data['pot'], label=f"T = {time_value} (y={y1})", linestyle='--')

        except Exception as e:
            print(f"处理文件 {file_name} 时出错: {e}")

    # 显示图形
    plt.xlabel("x")
    plt.ylabel("pot")
    plt.title("pot - x")
    plt.legend(frameon=False, ncol=2)
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    plt.gca().xaxis.set_ticks_position('bottom')
    plt.gca().yaxis.set_ticks_position('left')
    plt.gca().tick_params(axis='x', direction='in')
    plt.gca().tick_params(axis='y', direction='in')
    plt.show()

if __name__ == "__main__":
    # 文件夹路径和文件名前缀直接定义在脚本中
    folder_path = "D:\plan B\dataanl\csv\L2-20-10-cell"  # 替换为实际文件夹路径
    file_prefix = "L2-20-10-cell"  # 替换为实际文件名前缀

    # 输入需要处理的文件编号
    file_numbers_input = input("请输入需要处理的文件编号，用逗号分隔: ")
    try:
        file_numbers = [int(num.strip()) for num in file_numbers_input.split(',')]
    except ValueError:
        print("输入的文件编号格式不正确。")
        exit(1)

    # 调用函数处理并绘图
    read_and_plot(folder_path, file_prefix, file_numbers, font_size=20)
