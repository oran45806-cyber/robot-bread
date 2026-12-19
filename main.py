import os
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (250, 238, 220))
d = ImageDraw.Draw(img, "RGBA")

# warm kitchen backdrop
d.rectangle([0, 700, W, H], fill=(196, 138, 90))
d.rectangle([0, 690, W, 712], fill=(170, 112, 70))
for x in range(0, W, 128):
    d.line([x, 712, x - 60, H], fill=(180, 122, 78), width=4)
d.rounded_rectangle([90, 90, 420, 430], 24, fill=(214, 232, 222), outline=(190, 160, 120), width=10)
d.line([255, 90, 255, 430], fill=(190, 160, 120), width=8)
d.line([90, 260, 420, 260], fill=(190, 160, 120), width=8)
d.ellipse([140, 130, 230, 220], fill=(255, 214, 120))
d.rounded_rectangle([700, 120, 950, 150], 10, fill=(190, 150, 105))
for i, c in enumerate([(220, 120, 90), (120, 170, 140), (240, 200, 110)]):
    x = 730 + i * 75
    d.rounded_rectangle([x, 70, x + 52, 122], 8, fill=c)

# comically lopsided sourdough, held high
bread = [(250, 330), (300, 210), (470, 120), (660, 105), (800, 190),
         (825, 300), (740, 385), (560, 415), (380, 405), (275, 380)]
d.polygon(bread, fill=(205, 138, 72))
d.polygon([(300, 300), (380, 190), (560, 140), (720, 200), (760, 300),
           (640, 370), (450, 375), (330, 355)], fill=(226, 165, 95))
for pts in [[(400, 250), (520, 215), (640, 235)],
            [(430, 315), (560, 285), (690, 300)]]:
    d.line(pts, fill=(160, 98, 48), width=16)
    d.line([(x, y - 12) for x, y in pts], fill=(246, 220, 175), width=7)
for x, y, r in [(360, 270, 26), (700, 260, 20), (560, 180, 16)]:
    d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(250, 240, 220, 170))

# tiny robot body
d.rounded_rectangle([395, 640, 630, 850], 70, fill=(245, 240, 230), outline=(120, 110, 100), width=6)
d.rounded_rectangle([465, 705, 560, 790], 24, fill=(255, 224, 170), outline=(200, 160, 110), width=4)
heart = [(512, 775), (478, 735), (478, 715), (496, 705), (512, 718),
         (528, 705), (546, 715), (546, 735)]
d.polygon(heart, fill=(240, 140, 60))
# legs and feet
for x in (430, 545):
    d.rounded_rectangle([x, 835, x + 55, 905], 20, fill=(235, 228, 215), outline=(120, 110, 100), width=5)
    d.ellipse([x - 18, 890, x + 78, 930], fill=(245, 240, 230), outline=(120, 110, 100), width=5)
# arms raised, straining proudly
d.line([(420, 680), (330, 520), (320, 405)], fill=(235, 228, 215), width=52)
d.line([(605, 680), (700, 520), (715, 400)], fill=(235, 228, 215), width=52)
d.line([(420, 680), (330, 520), (320, 405)], fill=(120, 110, 100), width=6)
d.line([(605, 680), (700, 520), (715, 400)], fill=(120, 110, 100), width=6)
for x, y in [(318, 398), (717, 393)]:
    d.ellipse([x - 34, y - 30, x + 34, y + 30], fill=(245, 240, 230), outline=(120, 110, 100), width=5)
    for dx in (-20, 0, 20):
        d.line([(x + dx, y - 22), (x + dx, y - 44)], fill=(120, 110, 100), width=9)

# head with happy face
d.rounded_rectangle([380, 420, 645, 660], 95, fill=(248, 243, 233), outline=(120, 110, 100), width=6)
d.line([(512, 420), (512, 375)], fill=(120, 110, 100), width=8)
d.ellipse([488, 338, 536, 386], fill=(245, 150, 50), outline=(160, 95, 40), width=4)
d.rounded_rectangle([425, 465, 600, 600], 60, fill=(45, 42, 52))
for cx in (478, 548):
    d.arc([cx - 26, 505, cx + 26, 555], 200, 340, fill=(255, 205, 110), width=11)
d.arc([492, 535, 535, 575], 15, 165, fill=(255, 205, 110), width=9)
for cx in (448, 578):
    d.ellipse([cx - 18, 552, cx + 18, 572], fill=(255, 150, 110, 190))
for x in (368, 632):
    d.ellipse([x - 26, 515, x + 26, 585], fill=(240, 150, 70), outline=(140, 100, 70), width=5)

# flour dust everywhere
import random
random.seed(7)
for _ in range(260):
    x, y = random.randint(120, 910), random.randint(360, 960)
    r = random.randint(2, 7)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 245, 165))
for x, y, rx in [(512, 432, 90), (455, 655, 60), (300, 925, 150), (730, 925, 130)]:
    d.ellipse([x - rx, y - 16, x + rx, y + 16], fill=(255, 252, 245, 200))

# mixing bowl, the scene of the crime
d.polygon([(95, 800), (330, 800), (295, 915), (130, 915)], fill=(170, 200, 215), outline=(110, 140, 160))
d.ellipse([95, 775, 330, 825], fill=(250, 244, 230), outline=(110, 140, 160), width=5)
d.line([(250, 795), (345, 690)], fill=(170, 120, 75), width=16)
d.ellipse([330, 665, 372, 705], fill=(190, 140, 90))

# wobble lines: the loaf is heavy, the pride is heavier
for x, y in [(205, 300), (845, 285), (230, 430), (820, 420)]:
    d.arc([x - 28, y - 42, x + 28, y + 42], 300, 60, fill=(170, 130, 95), width=7)
# sparkles around the trophy loaf
for x, y, s in [(185, 180, 26), (870, 150, 30), (905, 330, 20), (150, 500, 18)]:
    d.polygon([(x, y - s), (x + s // 4, y - s // 4), (x + s, y),
               (x + s // 4, y + s // 4), (x, y + s), (x - s // 4, y + s // 4),
               (x - s, y), (x - s // 4, y - s // 4)], fill=(250, 190, 80))
# flour handprint on the belly
for dx, dy in [(0, 0), (-16, -20), (0, -26), (16, -20)]:
    d.ellipse([585 + dx - 8, 815 + dy - 8, 585 + dx + 8, 815 + dy + 8],
              fill=(255, 252, 245, 210))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
