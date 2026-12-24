"""Gera as figurinhas. python3 gerar.py [pacote ou figurinha ...]  (sem nome, faz todas; --lista mostra os nomes)
Sai em saida/<pacote>/ (WebP e PNG) e saida/<pacote>.wastickers, o arquivo que os aplicativos de figurinhas abrem."""
import os, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image
import motor
from pacotes import PACOTES

SAIDA = Path(__file__).resolve().parent / "saida"
AUTOR = "@pcoelhog"  # troque pelo seu nome, se for fazer os seus pacotes

def desenha(pid, i):
    nome, funcao, duracao, _ = PACOTES[pid][2][i]; motor.faz(nome, funcao, duracao, SAIDA / pid)

if __name__ == "__main__":
    so = sys.argv[1:]
    if "--lista" in so:
        for pid, (titulo, _, figs) in PACOTES.items(): print(f"{pid} ({titulo}): " + ", ".join(n for n, *_ in figs))
        sys.exit()
    fila = [(pid, i) for pid, p in PACOTES.items() for i, (n, *_) in enumerate(p[2]) if not so or pid in so or n in so]
    if not fila: sys.exit("Nada com esse nome. Veja os nomes com: python3 gerar.py --lista")
    for pid, _ in fila: (SAIDA / pid).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
        for x in [ex.submit(desenha, *a) for a in sorted(fila, key=lambda a: -PACOTES[a[0]][2][a[1]][2])]: x.result()
    for pid in dict.fromkeys(pid for pid, _ in fila):  # o pacote só é montado quando todas as figurinhas dele existem
        titulo, capa, figs = PACOTES[pid]; pasta = SAIDA / pid
        if not all((pasta / f"{n}.webp").exists() for n, *_ in figs): continue
        Image.open(pasta / f"{capa}.png").resize((96, 96), Image.LANCZOS).save(pasta / "icone.png", optimize=True)
        with zipfile.ZipFile(SAIDA / f"{pid}.wastickers", "w") as z:
            z.writestr("title.txt", titulo); z.writestr("author.txt", AUTOR); z.write(pasta / "icone.png", "tray.png")
            for n, *_ in figs: z.write(pasta / f"{n}.webp", f"{n}.webp")
        print(f"pronto: saida/{pid}.wastickers")
