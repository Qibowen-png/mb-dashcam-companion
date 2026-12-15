from PIL import Image, ImageDraw
import struct, io, os

SRC = "/home/user/Doubao/chats/38448232437049090/mac_project/icon_raw.png"
OUT = "/home/user/Doubao/chats/38448232437049090/mac_project/dashcam_app/Contents/Resources/AppIcon.icns"

base = Image.open(SRC).convert("RGB")
# macOS 图标规范: 内容占画布 ~82%, 外加超椭圆透明遮罩
S = 1024
canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))
content_size = int(S * 0.86)
img = base.resize((content_size, content_size), Image.LANCZOS)
# 圆角遮罩 (超椭圆近似)
mask = Image.new("L", (content_size, content_size), 0)
d = ImageDraw.Draw(mask)
r = int(content_size * 0.225)
d.rounded_rectangle([0, 0, content_size - 1, content_size - 1], radius=r, fill=255)
img.putalpha(mask)
off = (S - content_size) // 2
canvas.paste(img, (off, off), img)
canvas.save("/home/user/Doubao/chats/38448232437049090/mac_project/icon_master.png")

sizes = [(16, "ic11"), (32, "ic12"), (64, "ic12"), (128, "ic07"),
         (256, "ic08"), (512, "ic09"), (1024, "ic10")]

def png_bytes(im, size):
    r = im.resize((size, size), Image.LANCZOS)
    b = io.BytesIO()
    r.save(b, format="PNG", optimize=True)
    return b.getvalue()

chunks = []
for size, typ in sizes:
    data = png_bytes(canvas, size)
    chunks.append(typ.encode() + struct.pack(">I", len(data) + 8) + data)

body = b"".join(chunks)
total = len(body) + 8
with open(OUT, "wb") as f:
    f.write(b"icns" + struct.pack(">I", total) + body)
print("icns ok", os.path.getsize(OUT), "bytes")
