from PIL import Image, ImageDraw, ImageFont
import os

def create_xhs_text_post(main_text, sub_text, filename, bg_color="#FF2442", text_color="#FFFFFF"):
    # 小红书建议比例 3:4
    W, H = (1242, 1656)
    img = Image.new('RGB', (W, H), color=bg_color)
    d = ImageDraw.Draw(img)
    
    # 加载字体 (Windows 常用中文字体)
    try:
        font_main = ImageFont.truetype("msyhbd.ttc", 130) # 微软雅黑加粗
        font_sub = ImageFont.truetype("msyh.ttc", 70)
    except:
        font_main = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    # 绘制大标题 (自动换行)
    def draw_wrap_text(draw, text, font, color, y_start, max_width):
        lines = []
        words = list(text)
        current_line = ""
        for char in words:
            test_line = current_line + char
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if bbox[2] - bbox[0] < max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = char
        lines.append(current_line)
        
        current_y = y_start
        for line in lines:
            bbox = draw.textbbox((0, 0), line, font=font)
            w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
            draw.text(((W-w)/2, current_y), line, fill=color, font=font)
            current_y += h + 40
        return current_y

    # 1. 绘制顶部点致
    d.rectangle([100, 150, 250, 170], fill=text_color)
    
    # 2. 绘制主标题
    next_y = draw_wrap_text(d, main_text, font_main, text_color, 450, 1000)
    
    # 3. 绘制副标题
    draw_wrap_text(d, sub_text, font_sub, text_color, next_y + 100, 900)
    
    # 4. 绘制底部装饰
    d.text((100, 1450), "AI自动化获客实战", fill=text_color, font=font_sub)
    d.rectangle([100, 1550, 1142, 1560], fill=text_color)

    img.save(filename)
    print(f"XHS Style Post saved: {filename}")

# 生成第一张大字报
create_xhs_text_post(
    "同行在用AI悄悄收割\n你还在靠体力等死？", 
    "辞退那个月薪8k的运营\n我只用了1小时", 
    "xhs_viral_cover.png"
)
