# ============================================================
# 生成城市 Logo 测试图片（可用于「新建城市」的 Logo 上传框）
# 输出：sample_logos/ 下的 PNG / JPG / WEBP / GIF 四种格式
# 运行：py -3.9 make_sample_logos.py
# ============================================================
import os

from PIL import Image, ImageDraw, ImageFont

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SIZE = 512
FONT_CN = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_EN = r"C:\Windows\Fonts\segoeuib.ttf"


def vertical_gradient(size, top_color, bottom_color):
    """生成上下渐变底色"""
    img = Image.new("RGB", (size, size), top_color)
    draw = ImageDraw.Draw(img)
    for y in range(size):
        ratio = y / (size - 1)
        color = tuple(int(top_color[i] * (1 - ratio) + bottom_color[i] * ratio) for i in range(3))
        draw.line([(0, y), (size, y)], fill=color)
    return img


def draw_spaced_text(draw, text, font, center_x, y, fill, spacing=6):
    """绘制带字距的英文标题"""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = center_x - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + spacing


def make_logo(char, en, top_color, bottom_color, filename, fmt):
    img = vertical_gradient(SIZE, top_color, bottom_color).convert("RGBA")
    draw = ImageDraw.Draw(img)

    # 内边框
    overlay = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    odraw.rounded_rectangle([18, 18, SIZE - 18, SIZE - 18], radius=38,
                            outline=(255, 255, 255, 70), width=3)
    img = Image.alpha_composite(img, overlay)
    draw = ImageDraw.Draw(img)

    # 中文单字
    cn_font = ImageFont.truetype(FONT_CN, 210)
    bbox = draw.textbbox((0, 0), char, font=cn_font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text(((SIZE - w) / 2 - bbox[0], 120 - bbox[1]), char, font=cn_font, fill=(255, 255, 255, 255))

    # 分隔线
    draw.line([(SIZE / 2 - 46, 372), (SIZE / 2 + 46, 372)], fill=(255, 255, 255, 110), width=3)

    # 英文城市名
    en_font = ImageFont.truetype(FONT_EN, 34)
    draw_spaced_text(draw, en, en_font, SIZE / 2, 400, (255, 255, 255, 235), spacing=5)

    path = os.path.join(OUT_DIR, filename)
    if fmt == "PNG":
        img.save(path, format="PNG", optimize=True)
    elif fmt == "JPEG":
        img.convert("RGB").save(path, format="JPEG", quality=92, optimize=True)
    elif fmt == "WEBP":
        img.convert("RGB").save(path, format="WEBP", quality=90, method=6)
    elif fmt == "GIF":
        img.convert("RGB").convert("P", palette=Image.ADAPTIVE, colors=256).save(path, format="GIF", optimize=True)
    return path


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    logos = [
        ("蓉", "CHENGDU", (16, 159, 110), (5, 122, 85), "city_logo_chengdu.png", "PNG"),
        ("京", "BEIJING", (224, 36, 36), (155, 28, 28), "city_logo_beijing.jpg", "JPEG"),
        ("沪", "SHANGHAI", (30, 123, 214), (11, 79, 138), "city_logo_shanghai.webp", "WEBP"),
        ("深", "SHENZHEN", (14, 165, 164), (11, 107, 106), "city_logo_shenzhen.gif", "GIF"),
    ]
    for item in logos:
        path = make_logo(*item)
        size = os.path.getsize(path)
        with Image.open(path) as im:
            print("%-34s %-5s %sx%s  %.1f KB" % (os.path.basename(path), im.format, im.size[0], im.size[1], size / 1024))


if __name__ == "__main__":
    main()
