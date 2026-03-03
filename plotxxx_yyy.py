import os
import pandas as pd
import matplotlib.pyplot as plt
import argparse

def plot_scatter(file_path, save_path=None):
    """绘制并保存Y-x和Y-T散点图"""
    try:
        # 读取CSV文件
        df = pd.read_csv(file_path)
        
        # 检查必要列是否存在
        required_columns = ['L_x', 'L_y', 'T']
        if not all(col in df.columns for col in required_columns):
            missing = [col for col in required_columns if col not in df.columns]
            raise ValueError(f"CSV文件缺少必要列: {', '.join(missing)}")

        # 创建画布
        plt.figure(figsize=(5, 5))
        
        # # 绘制Y-x散点图
        # plt.subplot(1, 2, 1)
        # plt.scatter(df['L_x'], df['L_y'], c='b', alpha=0.6, edgecolors='w')
        # plt.title('Y-x Scatter Plot')
        # plt.xlabel('X')
        # plt.ylabel('Y')
        # plt.grid(True, linestyle='--', alpha=0.5)

        # 绘制Y-T散点图
        # plt.subplot(1, 2, 2)
        plt.scatter(df['T'], df['L_y'], c='b', alpha=0.6, edgecolors='w')
        plt.title('Y-T Scatter Plot')
        plt.xlabel('T')
        plt.ylabel('Y')
        plt.grid(True, linestyle='--', alpha=0.5)

        # 调整布局
        plt.tight_layout()

        # 保存图表（如果指定了保存路径）
        if save_path:
            # 确保输出目录存在
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"图表已保存至：{save_path}")

        # 显示图表
        plt.show()

    except FileNotFoundError:
        print(f"错误：文件 {file_path} 未找到")
    except Exception as e:
        print(f"发生错误：{str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='CSV数据可视化工具（支持L_x/L_y/T列）')
    parser.add_argument('--file', 
                       type=str, 
                       required=True,
                       help='CSV文件路径（例如：D:/data/sample.csv）')
    parser.add_argument('--save',
                       type=str,
                       default=None,
                       help='（可选）保存路径（例如：D:/output/scatter.png），不指定则只显示不保存')
    
    args = parser.parse_args()
    
    # 验证文件扩展名
    if not args.file.lower().endswith('.csv'):
        print("错误：请输入CSV文件路径")
    else:
        # 生成默认保存路径（如果未指定）
        if not args.save:
            base_name = os.path.splitext(os.path.basename(args.file))[0]
            args.save = f"{base_name}_scatter.png"
        
        plot_scatter(args.file, save_path=args.save)