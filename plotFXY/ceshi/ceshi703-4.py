import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_scatter(file_path, save_path=None):
    """绘制并保存Y-T散点图（无网格、透明背景）"""
    try:
        # 读取CSV文件
        df = pd.read_csv(file_path)
        
        # 检查必要列是否存在
        required_columns = ['L_x', 'L_y', 'T']
        if not all(col in df.columns for col in required_columns):
            missing = [col for col in required_columns if col not in df.columns]
            raise ValueError(f"CSV文件缺少必要列: {', '.join(missing)}")

        # 创建画布（透明背景）
        plt.figure(figsize=(10, 5), facecolor='none')
        
        # 设置字体大小
        plt.rcParams.update({'font.size': 24})
        
        # 绘制Y-T散点图（无网格）
        plt.scatter(df['T'], df['L_y'], c='b', alpha=0.6, edgecolors='w')
        plt.title('Dendrite tip position (Y) - time (T)')
        plt.xlabel('Time /s')
        plt.ylabel('Y /μm')
        
        # 关闭网格线
        plt.grid(False)

        # 设置坐标轴和图表区域透明
        ax = plt.gca()
        ax.set_facecolor('none')
        
        # 调整布局
        plt.tight_layout()

        # 保存图表（如果指定了保存路径）
        if save_path:
            # 确保输出目录存在
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            # 保存为透明背景PNG
            plt.savefig(save_path, dpi=300, bbox_inches='tight', transparent=True)
            print(f"图表已保存至：{save_path}")

        # 显示图表
        plt.show()

    except FileNotFoundError:
        print(f"错误：文件 {file_path} 未找到")
    except Exception as e:
        print(f"发生错误：{str(e)}")

if __name__ == "__main__":
    # 直接指定CSV文件路径和输出路径（修改为您的实际路径）
    input_csv = r"D:\plan B\dataanl\csv\L&V&other\md_L2-20-10-cell_402all.csv"  # 替换为您的CSV文件路径
    output_png = r'C:\Users\AL|P:?   
    # 验证文件扩展名
    if not input_csv.lower().endswith('.csv'):
        print("错误：请提供CSV文件路径")安置房哈哈  其发展的HAFHGNBZDHTS·FTH`G  x'b'GZ`
    else:】
、        plot_scatter(input_csv, save_path=output_png)                    哟空，，，，，，，，，，，，，，，，，，，，，，
】=、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、、