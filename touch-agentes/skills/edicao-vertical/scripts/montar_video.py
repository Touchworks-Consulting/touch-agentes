#!/usr/bin/env python3
"""Monta um vídeo vertical 1080x1920 a partir de uma gravação por fala.

Uso: python3 montar_video.py --brutos brutos/R01 --saida R01.mp4 [--trilha musica.mp3]

Lê brutos/R01/roteiro.json (id, falas, cartao_final) e os arquivos 1.mp4, 2.mp4... na ordem das falas.
Precisa só de Python 3 e ffmpeg.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LARGURA, ALTURA, FPS = 1080, 1920, 30
MARGEM_SEGURA = 320          # legenda acima dos 250 px da base
LETRAS_POR_LINHA = 26
SEGUNDOS_POR_ENQUADRAMENTO = 2.5
FOLGA = 0.12                 # respiro mantido antes e depois da voz
DURACAO_CARTAO = 2.5
EXTENSOES = (".mp4", ".mov", ".m4v", ".webm")


def parar(mensagem):
    sys.exit(f"Erro: {mensagem}")


def rodar(comando):
    r = subprocess.run(comando, capture_output=True, text=True)
    if r.returncode != 0:
        parar("o ffmpeg falhou:\n" + r.stderr[-1500:])
    return r


def duracao(arquivo):
    r = rodar(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(arquivo)])
    return float(r.stdout.strip())


def tem_audio(arquivo):
    r = rodar(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(arquivo)])
    return bool(r.stdout.strip())


def trecho_com_voz(arquivo, total):
    """Início e fim da voz, sem o silêncio das pontas."""
    r = rodar(["ffmpeg", "-hide_banner", "-i", str(arquivo), "-af", "silencedetect=noise=-35dB:d=0.3", "-f", "null", "-"])
    inicios = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    fins = [float(x) for x in re.findall(r"silence_end: (-?[\d.]+)", r.stderr)]
    inicio, fim = 0.0, total
    if inicios and inicios[0] < 0.05 and fins:
        inicio = max(0.0, fins[0] - FOLGA)
    if inicios and (len(fins) < len(inicios) or fins[-1] >= total - 0.05) and inicios[-1] > inicio:
        fim = min(total, inicios[-1] + FOLGA)
    return (inicio, fim) if fim - inicio >= 0.4 else (0.0, total)


def blocos_de_legenda(fala):
    """Quebra a fala em blocos de até duas linhas."""
    linhas, atual = [], ""
    for palavra in fala.split():
        if atual and len(atual) + 1 + len(palavra) > LETRAS_POR_LINHA:
            linhas.append(atual)
            atual = palavra
        else:
            atual = f"{atual} {palavra}".strip()
    if atual:
        linhas.append(atual)
    return [linhas[i:i + 2] for i in range(0, len(linhas), 2)]


def tempo_ass(s):
    c = round(s * 100)
    return f"{c // 360000}:{c // 6000 % 60:02d}:{c // 100 % 60:02d}.{c % 100:02d}"


def limpar_ass(t):
    return t.replace("\\", "/").replace("{", "(").replace("}", ")")


def escrever_legenda(destino, trechos, falas, cartao, inicio_cartao):
    eventos, relogio = [], 0.0
    for fala, (ini, fim) in zip(falas, trechos):
        blocos = blocos_de_legenda(fala)
        letras = [sum(len(l) for l in b) for b in blocos]
        t = relogio
        for bloco, n in zip(blocos, letras):
            dur = (fim - ini) * n / sum(letras)
            texto = "\\N".join(limpar_ass(l) for l in bloco)
            eventos.append(f"Dialogue: 0,{tempo_ass(t)},{tempo_ass(t + dur)},Legenda,,0,0,0,,{texto}")
            t += dur
        relogio += fim - ini
    if cartao:
        texto = "\\N".join(limpar_ass(l) for l in cartao)
        eventos.append(f"Dialogue: 0,{tempo_ass(inicio_cartao)},{tempo_ass(inicio_cartao + DURACAO_CARTAO)},Cartao,,0,0,0,,{texto}")
    destino.write_text(
        "[Script Info]\nScriptType: v4.00+\n"
        f"PlayResX: {LARGURA}\nPlayResY: {ALTURA}\nWrapStyle: 2\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\n"
        f"Style: Legenda,Inter,68,&H00FFFFFF,&H00201408,&H80000000,-1,1,5,2,2,60,60,{MARGEM_SEGURA}\n"
        "Style: Cartao,Inter,76,&H00FFFFFF,&H00201408,&H00000000,-1,1,0,0,5,80,80,0\n\n[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(eventos) + "\n",
        encoding="utf-8",
    )


def medir_volume(arquivo):
    r = rodar(["ffmpeg", "-hide_banner", "-i", str(arquivo), "-af", "ebur128", "-f", "null", "-"])
    achados = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(achados[-1]) if achados else None


def main():
    p = argparse.ArgumentParser(description="Monta um vídeo vertical a partir de uma gravação por fala")
    p.add_argument("--brutos", required=True, type=Path)
    p.add_argument("--saida", required=True, type=Path)
    p.add_argument("--trilha", type=Path)
    a = p.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        parar("ffmpeg não encontrado. Use o caminho do Canva descrito na skill.")
    arquivo_roteiro = a.brutos / "roteiro.json"
    if not arquivo_roteiro.exists():
        parar(f"falta {arquivo_roteiro}")
    roteiro = json.loads(arquivo_roteiro.read_text(encoding="utf-8"))
    falas = [f.strip() for f in roteiro.get("falas", []) if f.strip()]
    if not falas:
        parar("o roteiro.json não tem falas")
    if a.trilha and not a.trilha.exists():
        parar(f"trilha não encontrada: {a.trilha}")

    clipes, faltam = [], []
    for n in range(1, len(falas) + 1):
        achado = next((c for c in a.brutos.iterdir() if c.stem == str(n) and c.suffix.lower() in EXTENSOES), None)
        if achado is None:
            faltam.append(str(n))
        else:
            clipes.append(achado)
    if faltam:
        parar("faltam as gravações das falas " + ", ".join(faltam))
    mudos = [c.name for c in clipes if not tem_audio(c)]
    if mudos:
        parar("sem som nestes arquivos: " + ", ".join(mudos))

    trechos = [trecho_com_voz(c, duracao(c)) for c in clipes]
    cartao = [str(l) for l in roteiro.get("cartao_final", []) if str(l).strip()]
    falado = sum(f - i for i, f in trechos)
    total = falado + (DURACAO_CARTAO if cartao else 0)

    a.saida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as pasta:
        legenda = Path(pasta) / "legenda.ass"
        escrever_legenda(legenda, trechos, falas, cartao, falado)

        entradas, filtros, juntar = [], [], ""
        zoom = f"if(mod(floor(t/{SEGUNDOS_POR_ENQUADRAMENTO}),2),1.1,1)"
        for i, (clipe, (ini, fim)) in enumerate(zip(clipes, trechos)):
            entradas += ["-i", str(clipe)]
            filtros.append(
                f"[{i}:v:0]trim={ini:.3f}:{fim:.3f},setpts=PTS-STARTPTS,fps={FPS},"
                f"scale={LARGURA}:{ALTURA}:force_original_aspect_ratio=increase,crop={LARGURA}:{ALTURA},"
                f"scale=w='2*trunc({LARGURA}*{zoom}/2)':h='2*trunc({ALTURA}*{zoom}/2)':eval=frame,"
                f"crop={LARGURA}:{ALTURA},setsar=1,format=yuv420p[v{i}]"
            )
            filtros.append(
                f"[{i}:a:0]atrim={ini:.3f}:{fim:.3f},asetpts=PTS-STARTPTS,aresample=48000,"
                f"aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]"
            )
            juntar += f"[v{i}][a{i}]"
        partes = len(clipes)
        if cartao:
            filtros.append(f"color=c=0x0F1533:s={LARGURA}x{ALTURA}:r={FPS}:d={DURACAO_CARTAO},format=yuv420p,setsar=1[vc]")
            filtros.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{DURACAO_CARTAO},aformat=sample_fmts=fltp:channel_layouts=stereo[ac]")
            juntar += "[vc][ac]"
            partes += 1
        filtros.append(f"{juntar}concat=n={partes}:v=1:a=1[vj][aj]")
        filtros.append("[vj]ass=legenda.ass[vf]")
        voz = "[aj]"
        if a.trilha:
            entradas += ["-stream_loop", "-1", "-i", str(a.trilha)]
            filtros.append(f"[{len(clipes)}:a:0]atrim=0:{total:.3f},aresample=48000,volume=0.12,afade=t=out:st={max(0, total - 1.5):.3f}:d=1.5[musica]")
            filtros.append("[aj][musica]amix=inputs=2:duration=first:normalize=0[mix]")
            voz = "[mix]"
        filtros.append(f"{voz}loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[af]")

        entradas = [str(Path(x).resolve()) if entradas[k - 1] == "-i" else x for k, x in enumerate(entradas)]
        r = subprocess.run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *entradas, "-filter_complex", ";".join(filtros),
             "-map", "[vf]", "-map", "[af]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.3f}", str(a.saida.resolve())],
            cwd=pasta, capture_output=True, text=True,
        )
        if r.returncode != 0:
            parar("o ffmpeg falhou:\n" + r.stderr[-1500:])

    print(json.dumps({
        "video": str(a.saida),
        "duracao_s": round(duracao(a.saida), 1),
        "tamanho": f"{LARGURA}x{ALTURA}",
        "volume_lufs": medir_volume(a.saida),
        "falas": len(falas),
        "cartao_final": bool(cartao),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
