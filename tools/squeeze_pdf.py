# Vector-preserving vertical squeeze for lead sheets: cut each page into horizontal content bands and
# restack them on ONE tall page with gaps capped at GAP points, so more fits in a page-width view.
# EDGE drops bands lying entirely within EDGE points of a page's top/bottom (browser print headers/footers).
# usage: python3 tools/squeeze_pdf.py in.pdf out.pdf [GAP=10] [MARGIN=14] [EDGE=0]   (needs pikepdf, Pillow, pdftoppm)
import sys, subprocess, tempfile, os, glob
import pikepdf
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else 10
MARGIN = float(sys.argv[4]) if len(sys.argv) > 4 else 14
EDGE = float(sys.argv[5]) if len(sys.argv) > 5 else 0
DPI = 144
k = 72 / DPI
pdf = pikepdf.open(src)
bands = []  # (page index, top, bottom) in points, top-down
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['pdftoppm', '-r', str(DPI), '-gray', '-png', src, os.path.join(td, 'p')], check=True)
    for pi, f in enumerate(sorted(glob.glob(os.path.join(td, 'p-*.png')))):
        im = Image.open(f).convert('L'); W, H = im.size; px = im.load()
        rows = [any(px[x, y] < 200 for x in range(W)) for y in range(H)]
        y = 0
        while y < H:
            if rows[y]:
                s = y
                while y < H and rows[y]: y += 1
                a, b = s * k, y * k
                if not (b <= EDGE or a >= H * k - EDGE):
                    bands.append((pi, a, b))
            y += 1
pages = [pikepdf.Page(p) for p in pdf.pages]
mbs = [[float(v) for v in p.mediabox] for p in pages]
pw = max(m[2] - m[0] for m in mbs)
out_pos = []; cur = MARGIN; prev = None
for pi, a, b in bands:
    if prev is not None:
        cur += GAP if pi != prev[0] else min(a - prev[1], GAP)
    out_pos.append((pi, a, b, cur)); cur += b - a; prev = (pi, b)
newh = cur + MARGIN
out = pikepdf.new()
np_ = out.add_blank_page(page_size=(pw, newh))
used = sorted({pi for pi, *_ in bands})
xo = {pi: out.copy_foreign(pages[pi].as_form_xobject()) for pi in used}
np_.obj.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary({f'/Fx{pi}': xo[pi] for pi in used}))
ops = []; pad = 1.0
for pi, a, b, ny in out_pos:
    mb = mbs[pi]; ph = mb[3] - mb[1]
    dy = (newh - ny) - (ph - a)  # source top (PDF y = ph-a) -> dest top (newh-ny)
    ops.append(f'q 1 0 0 1 {-mb[0]:.3f} {dy - mb[1]:.3f} cm {mb[0]:.3f} {ph - b - pad + mb[1]:.3f} '
               f'{mb[2] - mb[0]:.3f} {b - a + 2 * pad:.3f} re W n /Fx{pi} Do Q')
np_.obj.Contents = out.make_stream('\n'.join(ops).encode())
out.save(dst)
print(f'{len(pages)} page(s), {len(bands)} bands, total height {sum(m[3] - m[1] for m in mbs):.0f} -> {newh:.0f} pt')
