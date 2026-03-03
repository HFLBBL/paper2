from PIL import Image, ImageDraw, ImageFont
import math

def create_lightning_arrow(output_path="lightning_arrow.png", width=300, height=100):
    # 创建透明背景图像
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 定义箭头参数
    arrow_length = width * 0.7  # 缩短箭杆长度
    arrow_start_x = width * 0.1
    arrow_end_x = arrow_start_x + arrow_length
    arrow_y = height / 2
    arrow_head_size = height * 0.4  # 增大箭头头部尺寸
    
    # 绘制渐变箭杆(确保不超过箭头尾部)
    for x in range(int(arrow_start_x), int(arrow_end_x - arrow_head_size/2)):
        # 计算渐变比例 (0到1)
        ratio = (x - arrow_start_x) / (arrow_length - arrow_head_size/2)
        
        # 从荧光蓝(#00F7FF)渐变到淡蓝色(#A6F0FF)
        r = int(0 * (1 - ratio) + 166 * ratio)
        g = int(247 * (1 - ratio) + 240 * ratio)
        b = int(255 * (1 - ratio) + 255 * ratio)
        
        # 绘制更宽的垂直线
        line_top = arrow_y - height * 0.15  # 增加宽度
        line_bottom = arrow_y + height * 0.15  # 增加宽度
        draw.line([(x, line_top), (x, line_bottom)], fill=(r, g, b, 255), width=2)  # 增加线宽
    
    # 绘制更大的箭头头部(三角形)
    arrow_points = [
        (arrow_end_x, arrow_y),  # 尖端
        (arrow_end_x - arrow_head_size, arrow_y - arrow_head_size * 0.8),  # 上角 (调整比例使更宽)
        (arrow_end_x - arrow_head_size, arrow_y + arrow_head_size * 0.8)  # 下角 (调整比例使更宽)
    ]
    draw.polygon(arrow_points, fill=(166, 240, 255, 255))  # 淡蓝色箭头头部
    
    # 保存图像
    img.save(output_path, "PNG")
    print(f"闪电箭头图像已保存为 {output_path}")

# 生成图像
create_lightning_arrow()