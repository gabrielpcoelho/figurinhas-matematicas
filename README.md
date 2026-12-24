# Figurinhas matemáticas

Figurinhas de WhatsApp sobre matemática e física, desenhadas com código. São 66, em nove pacotes, do canal [@pcoelhog](https://www.youtube.com/@pcoelhog).

**Quer só usar?** Baixe grátis em **[pcoelhog.com.br/figurinhas.html](https://pcoelhog.com.br/figurinhas.html)**. Lá também tem o passo a passo para pôr no WhatsApp.

<p>
<img src="exemplos/foi-a-parabola.webp" width="200" alt="Não fui eu, foi a parábola: o gato empurra o copo da mesa com a cabeça e ele cai em uma parábola">
<img src="exemplos/soneca-de-fibonacci.webp" width="200" alt="Soneca de Fibonacci: um gato dormindo enrolado na espiral">
<img src="exemplos/orelhas-de-gato.webp" width="200" alt="Cada orelha: 180° de fofura, a soma dos ângulos internos de um triângulo">
<img src="exemplos/altos-e-baixos.webp" width="200" alt="A vida tem altos e baixos, com um círculo que desenha a senoide">
</p>

A matemática faz parte do desenho: a cauda do gato é uma senoide, o copo cai em parábola, e a árvore de Natal é o triângulo de Pascal. O `conferir.py` refaz as contas.

![Todas as figurinhas](exemplos/todas.webp)

## Como gerar

Precisa de Python 3.10 ou mais novo e de Node.js.

```bash
pip install -r requirements.txt
npm install                      # baixa o Puppeteer e um Chrome só para ele
python3 gerar.py --lista         # mostra os pacotes e as figurinhas
python3 gerar.py gatinhos        # um pacote
python3 gerar.py sete-vidas      # uma figurinha
python3 gerar.py                 # todas (demora alguns minutos)
python3 conferir.py              # confere as contas e os limites do WhatsApp
```

Para usar um Chrome já instalado: `PUPPETEER_SKIP_DOWNLOAD=1 npm install` e depois `CHROME=/usr/bin/google-chrome python3 gerar.py`.

O resultado sai em `saida/`: cada figurinha em WebP e PNG, e cada pacote em `.wastickers`, que os aplicativos de figurinhas abrem. A letra π usa a fonte DejaVu Sans do sistema; sem ela, sai com outra fonte.

## Como funciona

1. Cada figurinha é uma função em Python que recebe o tempo, em segundos, e devolve um desenho em SVG de 512 por 512.
2. O `render.mjs` abre o SVG no Chrome e fotografa cada quadro com fundo transparente.
3. O `motor.py` põe a base roxa e o contorno branco em volta do desenho e grava em WebP, baixando a qualidade só até caber no limite do WhatsApp (500 KB para as animadas, 100 KB para as paradas).

| Arquivo | O que tem |
|---|---|
| `motor.py` | ferramentas de desenho, contorno e gravação |
| `classicas.py` | Respostas exatas e Matemática animada |
| `gatinhos.py` | Gatinhos matemáticos |
| `pacotes.py` | Natal, Ano-Novo, fractais, física, Física do Pará e Santarém, e a lista de pacotes |
| `gerar.py`, `conferir.py` | geração e conferência |

## Faça a sua

Acrescente uma função e ponha o nome dela na lista `PACOTES`, no fim do `pacotes.py`:

```python
def bolinha(t):
    x = 256 + 150 * math.cos(2 * pi * t / 2.4)      # uma volta completa em 2,4 s, para o ciclo fechar
    return C(x, 180, 40, AM) + T("VAI E VOLTA", 400, 70)
```

A entrada na lista é `("vai-e-volta", bolinha, 2.4, "Uma bolinha que vai e volta")`: nome, função, duração em segundos (0 para parada) e texto alternativo. Um pacote tem de 3 a 30 figurinhas, todas animadas ou todas paradas.

## Feito com IA

O código e os desenhos foram feitos com o [Claude Code](https://claude.com/claude-code), usando o modelo Claude Opus 5.6, da Anthropic. As ideias, as escolhas e a revisão são do autor do canal. Os desenhos são feitos do zero em código, sem fotos nem imagens de terceiros.

## Licença

O código e as figurinhas podem ser usados de graça, **sem fins comerciais**, pela licença [PolyForm Noncommercial 1.0.0](LICENSE).

- **Pode:** usar nas conversas, na sala de aula e em projetos pessoais, mudar os desenhos e compartilhar, mantendo o aviso de autoria e a licença.
- **Não pode sem autorização:** vender as figurinhas ou o código, nem usá-los em produto ou serviço pago. Para isso, escreva para contato@pcoelhog.com.br.
- A fonte Montserrat, em `fontes/`, tem licença própria, a [SIL Open Font License](fontes/OFL.txt).
- O nome e o logo do canal @pcoelhog não fazem parte da licença. Se criar os seus pacotes, troque o `AUTOR` no `gerar.py`.
- WhatsApp é marca da Meta. Este projeto não tem ligação com a empresa.

## Mais do canal

- Site, com os vídeos: [pcoelhog.com.br](https://pcoelhog.com.br)
- YouTube: [@pcoelhog](https://www.youtube.com/@pcoelhog)
