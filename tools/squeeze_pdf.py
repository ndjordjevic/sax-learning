# Vector-preserving vertical squeeze for 1-page lead sheets: cut the page into horizontal content
# bands and restack them with gaps capped at GAP points, so more fits in a page-width view.
# usage: python3 tools/squeeze_pdf.py in.pdf out.pdf [GAP=10] [MARGIN=14]   (needs pikepdf, Pillow, pdftoppm)
import sys, subprocess, tempfile, os
import pikepdf
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else 10
MARGIN = float(sys.argv[4]) if len(sys.argv) > 4 else 14
DPI = 144
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', '-png', '-singlefile', src, os.path.join(td, 'p')], check=True)
    im = Image.open(os.path.join(td, 'p.png')).convert('L')
W, H = im.size
px = im.load()
rows = [any(px[x, y] < 200 for x in range(0, W, 1)) for y in range(H)]
bands = []; y = 0
while y < H:
    if rows[y]:
        s = y
        while y < H and rows[y]: y += 1
        bands.append([s, y])
    y += 1
k = 72 / DPI
bands = [(a * k, b * k) for a, b in bands]  # top-down, in points
pdf = pikepdf.open(src)
page = pikepdf.Page(pdf.pages[0])
mb = [float(v) for v in page.mediabox]
pw, ph = mb[2] - mb[0], mb[3] - mb[1]
# new layout
out_pos = []; cur = MARGIN
prev_end = None
for a, b in bands:
    if prev_end is not None:
        cur += min(a - prev_end, GAP)
    out_pos.append((a, b, cur)); cur += b - a; prev_end = b
newh = cur + MARGIN
first_top = bands[0][0]
out = pikepdf.new()
xobj = out.copy_foreign(page.as_form_xobject())
np_ = out.add_blank_page(page_size=(pw, newh))
np_.obj.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fx=xobj))
ops = []
pad = 1.0
for a, b, ny in out_pos:
    # source band (top-down a..b) -> PDF y: from ph-b to ph-a ; dest top at ny -> PDF y newh-ny
    dy = (newh - ny) - (ph - a)
    y0 = ph - b - pad
    ops.append(f'q 1 0 0 1 {-mb[0]:.3f} {dy - mb[1]:.3f} cm {mb[0]:.3f} {y0 + mb[1]:.3f} {pw:.3f} {b - a + 2*pad:.3f} re W n /Fx Do Q')
np_.obj.Contents = out.make_stream('\n'.join(ops).encode())
out.save(dst)
print(f'{len(bands)} bands, height {ph:.0f} -> {newh:.0f} pt')
