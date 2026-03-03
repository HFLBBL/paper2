import pandas as pd
import matplotlib.pyplot as plt
import os

# 配置参数
data_dir = r'D:\plan B\dataanl\csv\L&V&other'  # CSV文件所在目录
output_dir = r'D:\plan B\dataanl\csv\pt_top'  # 图像保存目录
file_names = [
    "md_L2-20-10-cell_402all.csv",
    "md_L2-40-20-cell_402all.csv",
    "md_L2-60-30-cell_402all.csv",
    "md_L2-80-40-cell_402all.csv",
    "md_L2-100-50-cell_402all.csv",
]
x_col = "L_x"  # X轴列名
y_col = "L_y"  # Y轴列名
point_size = 20  # 散点大小
alpha_value = 0.6  # 透明度

# 确保输出目录存在
os.makedirs(output_dir, exist_ok=True)

# 创建总图
plt.figure(figsize=(12, 8))

# 定义颜色列表
colors = ['blue', 'green', 'red', 'purple', 'orange']

# 遍历所有文件
for idx, file_name in enumerate(file_names):
    file_path = os.path.join(data_dir, file_name)
    
    try:
        df = pd.read_csv(file_path)
        
        if x_col not in df.columns or y_col not in df.columns:
            print(f"文件 {file_path} 中缺少所需列，跳过...")
            continue
        
        label = os.path.splitext(file_name)[0]
        
        # ========== 绘制总散点图 ==========
        plt.scatter(df[x_col], df[y_col], s=point_size, alpha=alpha_value,
                   color=colors[idx % len(colors)], label=label)
        
        # ========== 为每个文件单独绘制散点图 ==========
        plt.figure(figsize=(10, 6))
        plt.scatter(df[x_col], df[y_col], s=point_size+5, alpha=0.7,
                   color=colors[idx % len(colors)])
        plt.title(f"Top Trail Scatter - {label}", fontsize=14)
        plt.xlabel(x_col, fontsize=12)
        plt.ylabel(y_col, fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.5)
        plt.tight_layout()
        
        # 保存单个散点图
        single_plot_path = os.path.join(output_dir, f"scatter_{label}.png")
        plt.savefig(single_plot_path, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"已保存单个散点图: {single_plot_path}")
        
    except FileNotFoundError:
        print(f"文件 {file_path} 不存在，跳过...")
        continue
    except Exception as e:
        print(f"处理文件 {file_path} 时出错: {e}")
        continue

# ========== 完成总散点图设置 ==========
plt.title("Top Trail Scatter - All", fontsize=16)
plt.xlabel(x_col, fontsize=14)
plt.ylabel(y_col, fontsize=14)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()

# 保存总散点图
overview_plot_path = os.path.join(output_dir, "2_X_scatter_all.png")
plt.savefig(overview_plot_path, dpi=300, bbox_inches='tight')
print(f"已保存总览散点图: {overview_plot_path}")
plt.close()