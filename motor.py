"""Motor das figurinhas: ferramentas de desenho em SVG, fundo com contorno branco e gravação em WebP.
Caminho: função Python -> SVG 512x512 -> Chrome (render.mjs) -> recorte com base roxa e contorno branco -> WebP dentro do limite do WhatsApp."""
import base64, json, math, subprocess, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

AQUI = Path(__file__).resolve().parent
AM, AG, CO, LI, VE, BR, RX, MED = '#FFD23F', '#3EC1D3', '#FF6B6B', '#9B8CFF', '#7BE07B', '#F5F5F5', '#1B1535', '#31267E'
FPS = 12.5; pi = math.pi

def T(s, y, tam, cor=BR, x=256, w=444, extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{tam}" fill="{cor}" data-w="{w}" {extra}>{s}</text>'
def L(pts, cor, larg=10, fill='none', fecha=False, extra=''):
    return f'<path d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in pts)}{"Z" if fecha else ""}" fill="{fill}" stroke="{cor}" stroke-width="{larg}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def C(x, y, r, fill='none', cor='none', larg=0):
    return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}" stroke="{cor}" stroke-width="{larg}"/>'
def G(s, extra): return f'<g {extra}>{s}</g>'
def pol(cx, cy, r, g): return cx + r * math.cos(math.radians(g)), cy - r * math.sin(math.radians(g))
def seta(x0, y0, x1, y1, cor, larg=16, p=44):
    a = math.atan2(y1 - y0, x1 - x0); bx, by = x1 - p * .8 * math.cos(a), y1 - p * .8 * math.sin(a)
    q = [(x1, y1)] + [(x1 - p * math.cos(a + s * .5), y1 - p * math.sin(a + s * .5)) for s in (1, -1)]
    return L([(x0, y0), (bx, by)], cor, larg) + L(q, cor, 6, cor, True)
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)

def base(alfa):
    """Fundo roxo e contorno branco em volta do desenho (em 1024 px)."""
    d = nd.distance_transform_edt(alfa < 60); g = nd.binary_fill_holes(d <= 52)
    miolo = g & (nd.distance_transform_edt(g) > 28); miolo = nd.gaussian_filter(nd.binary_fill_holes(miolo).astype(np.float32), 9) > .5
    fora = nd.distance_transform_edt(~miolo); im = np.zeros(alfa.shape + (4,), np.uint8)
    im[..., :3] = 255; im[..., 3] = np.clip(16.5 - fora, 0, 1) * 255; im[miolo] = (0x1B, 0x15, 0x35, 255)
    return Image.fromarray(im)

def faz(nome, f, dur, pasta):
    n = round(dur * FPS) if dur else 1
    with tempfile.TemporaryDirectory() as tmp:
        qs = [(f'{tmp}/{i:03}.png', f(i / FPS) if dur else f()) for i in range(n)]
        fonte = base64.b64encode((AQUI / 'fontes/montserrat-latin-wght-normal.woff2').read_bytes()).decode()
        Path(f'{tmp}/q.json').write_text(json.dumps({'fonte': fonte, 'quadros': qs}))
        subprocess.run(['node', str(AQUI / 'render.mjs'), f'{tmp}/q.json'], check=True)
        ims = [Image.open(q[0]).convert('RGBA') for q in qs]
    borda = 100; alfa = np.pad(np.max([np.asarray(i)[..., 3] for i in ims], axis=0), borda)
    fundo = base(alfa); bb = fundo.getbbox(); lado = max(bb[2] - bb[0], bb[3] - bb[1], 992) * 512 / 496   # 8 px livres em volta
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2; prontos = []
    for i in ims:
        q = fundo.copy(); q.alpha_composite(i, (borda, borda))
        prontos.append(q.crop([round(v) for v in (cx - lado / 2, cy - lado / 2, cx + lado / 2, cy + lado / 2)]).resize((512, 512), Image.LANCZOS))
    folga = min(k if j < 2 else 512 - k for j, k in enumerate(prontos[0].getbbox()))
    lim = 490_000 if dur else 98_000; dest = pasta / f'{nome}.webp'
    for ql in (90, 72, 56, 42, 30):
        if dur: prontos[0].save(dest, save_all=True, append_images=prontos[1:], duration=round(1000 / FPS), loop=0, quality=ql, method=4)
        else: prontos[0].save(dest, quality=ql, method=6)
        if dest.stat().st_size <= lim: break
    prontos[0].save(pasta / f'{nome}.png', optimize=True)
    print(f'{nome}: {n} quadros, {dest.stat().st_size/1000:.0f} KB, qualidade {ql}, folga {folga} px')
