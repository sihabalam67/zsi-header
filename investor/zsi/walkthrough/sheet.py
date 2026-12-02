"""Contact sheets of the stills: python3 sheet.py -> build/sheet_chN.jpg"""
import glob, os, re, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
for ch in sorted({re.match(r'ch(\d+)_', os.path.basename(f)).group(1) for f in glob.glob(os.path.join(HERE, 'build/stills/ch*_*.jpg'))}, key=int):
    fs = sorted(glob.glob(os.path.join(HERE, f'build/stills/ch{ch}_*.jpg')))
    cols, w, h = 4, 480, 270
    rows = (len(fs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * w, rows * (h + 22)), 'white')
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(fs):
        x, y = (i % cols) * w, (i // cols) * (h + 22)
        sheet.paste(Image.open(f).resize((w, h)), (x, y + 22))
        d.text((x + 6, y + 4), os.path.basename(f)[:-4], fill='black')
    sheet.save(os.path.join(HERE, f'build/sheet_ch{ch}.jpg'), quality=80)
    print(ch, len(fs))
