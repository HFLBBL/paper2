import numpy as np
import matplotlib.pyplot as plt

def quick_dendrite():
    """
    最简洁的锂枝晶绘制方法
    """
    fig, ax = plt.subplots(figsize=(6, 8), facecolor='white')
    ax.set_facecolor('white')
    
    # 定义枝晶结构 - 使用简单的线条
    branches = [
        # 主干
        {'points': [(5, 0), (5.1, 3), (5.2, 6), (5.3, 9)], 'width': 3.5},
        # 左分支
        {'points': [(5.1, 2), (4.5, 3.5), (4, 5.5), (3.8, 8)], 'width': 2.0},
        {'points': [(5.15, 4), (4.6, 5.5), (4.2, 7.5), (4, 10)], 'width': 1.8},
        # 右分支
        {'points': [(5.1, 2), (5.7, 3.5), (6.2, 5.5), (6.5, 8)], 'width': 2.0},
        {'points': [(5.15, 4), (5.8, 5.5), (6.3, 7.5), (6.6, 10)], 'width': 1.8},
    ]
    
    # 绘制所有分支
    for branch in branches:
        points = np.array(branch['points'])
        # 线性插值使曲线更平滑
        t = np.linspace(0, 1, 20)
        x = np.interp(t, np.linspace(0, 1, len(points)), points[:, 0])
        y = np.interp(t, np.linspace(0, 1, len(points)), points[:, 1])
        
        # 绘制线条
        ax.plot(x, y, color='#808080', linewidth=branch['width'], 
               alpha=0.9, solid_capstyle='round', zorder=2)
    
    # 添加末端圆点
    end_points = [(3.8, 8), (4, 10), (6.5, 8), (6.6, 10), (5.3, 9)]
    for x, y in end_points:
        circle = plt.Circle((x, y), 0.2, color='#808080', alpha=0.9, zorder=3)
        ax.add_patch(circle)
    
    # 设置坐标轴
    ax.set_xlim(2, 8)
    ax.set_ylim(-0.5, 11)
    ax.set_aspect('equal')
    ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('quick_dendrite.png', dpi=300, bbox_inches='tight')
    plt.show()

quick_dendrite()