from PIL import Image, ImageDraw, ImageFont
import os

def create_banner(text, filename, bg_color, text_color):
    # Create a 800x450 banner
    W, H = (800, 450)
    img = Image.new('RGB', (W, H), color=bg_color)
    d = ImageDraw.Draw(img)
    
    # Try to load a font, otherwise use default
    try:
        # On Windows, Arial is usually available
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        font = ImageFont.load_default()
    
    # Calculate text position
    bbox = d.textbbox((0, 0), text, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((W-w)/2, (H-h)/2), text, fill=text_color, font=font)
    
    # Add some "AI" flair line
    d.line([(100, 300), (700, 300)], fill=text_color, width=2)
    
    img.save(filename)
    print(f"Banner saved: {filename}")

# Create n8n banner
create_banner("n8n LeadGen Agent", "n8n_banner.png", "#1a1a1a", "#ff4b4b")
# Create DeepSeek banner
create_banner("DeepSeek AI Guide", "deepseek_banner.png", "#003366", "#ffffff")
