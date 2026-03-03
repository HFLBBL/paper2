import pandas as pd
import os
import argparse

def get_max_values(directory):
    results = []
    
    # 获取目录中所有CSV文件
    csv_files = [f for f in os.listdir(directory) if f.endswith('.csv')]
    
    if not csv_files:
        print(f"目录 {directory} 中没有找到CSV文件")
        return results
    
    for filename in csv_files:
        filepath = os.path.join(directory, filename)
        try:
            # 读取CSV文件
            df = pd.read_csv(filepath)
            
            # 检查必要的列是否存在
            if 'L_x' not in df.columns or 'ave1' not in df.columns:
                print(f"警告: 文件 {filename} 缺少所需的列，已跳过")
                continue
                
            # 获取最大值
            max_L_x = df['L_x'].max()
            max_ave1 = df['ave1'].max()
            
            results.append({
                'Filename': filename,
                'Max_L_x': max_L_x,
                'Max_ave1': max_ave1
            })
            
        except Exception as e:
            print(f"处理文件 {filename} 时出错: {e}")
    
    return results

def main():
    # 设置命令行参数解析
    parser = argparse.ArgumentParser(description='处理目录中的所有CSV文件，提取L_x和ave1列的最大值')
    parser.add_argument('directory', help='包含CSV文件的目录路径')
    args = parser.parse_args()
    
    # 检查目录是否存在
    if not os.path.isdir(args.directory):
        print(f"错误: 目录 {args.directory} 不存在")
        return
    
    results = get_max_values(args.directory)
    
    if not results:
        print("没有找到包含所需列的有效CSV文件")
        return
    
    # 打印结果
    print("\n结果:")
    print("{:<20} {:<15} {:<15}".format("文件名", "Max_L_x", "Max_ave1"))
    print("-" * 50)
    for res in results:
        filename = res['Filename']
        max_lx = str(res['Max_L_x'])
        max_ave1 = str(res['Max_ave1'])
        print(f"{filename:<20} {max_lx:<15} {max_ave1:<15}")

if __name__ == "__main__":
    main()