# Convert gen.js PNG output to the web: webp, phones 600 px wide, compare pictures 900 px wide.
# python3 -I webp.py <png dir> <out dir>
import sys, os, glob
from PIL import Image
src, dst = sys.argv[1:3]; os.makedirs(dst, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, '*.png'))):
    n = os.path.basename(f)[:-4]
    if n.startswith('chat-') or '__chat-' in n: continue  # only used inside the compare picture
    im = Image.open(f).convert('RGBA'); w = 900 if im.width > im.height * 0.8 else 600
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    d = dst
    if '__' in n: sub, n = n.split('__', 1); d = os.path.join(dst, sub); os.makedirs(d, exist_ok=True)  # lang__name -> <dst>/lang/name
    im.save(os.path.join(d, n + '.webp'), 'WEBP', quality=84, method=4)
print(len(glob.glob(os.path.join(dst, '**', '*.webp'), recursive=True)), 'webp in', dst)
