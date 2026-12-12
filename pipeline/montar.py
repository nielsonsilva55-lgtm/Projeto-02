"""Monta o episódio final: clipes + vozes + trilha + SFX + legenda com destaque + títulos.

Uso: python3 pipeline/montar.py episodios/ep01-a-corrente
Saída: <episodio>/gerado/final.mp4 (1080x1920, 30 fps, -14 LUFS)
Requer: ffmpeg com libass, fonte Montserrat (apt install fonts-montserrat), faster-whisper.
"""
import json, pathlib, re, subprocess, sys
import numpy as np

W, H, FPS = 1080, 1920, 30
GAP = 0.22          # respiro entre falas na mesma cena
CAUDA = 0.35        # quadro congelado no fim de cada cena
FIM = 1.8           # duração do cartão "CONTINUA..."
AMARELO, BRANCO = "&H0000E5FF&", "&H00FFFFFF&"


def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Falhou: {' '.join(map(str, a))[:300]}\n{r.stderr[-1500:]}")
    return r.stdout


def dur(f):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)))


def pcm(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def tempos_palavras(modelo, arquivo, texto):
    """Tempo de cada palavra do TEXTO DO ROTEIRO (grafia correta), usando o Whisper só para cronometrar."""
    palavras = texto.split()
    segs, _ = modelo.transcribe(pcm(arquivo), language="pt", word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    if len(ws) == len(palavras):
        return [(p, w.start, w.end) for p, w in zip(palavras, ws)]
    # contagem diferente (ex.: "800" x "Oitocentos"): distribui pelo tamanho das palavras
    ini = ws[0].start if ws else 0.0
    fim = ws[-1].end if ws else dur(arquivo)
    pesos = np.array([len(p) + 2 for p in palavras], float)
    cortes = ini + np.concatenate([[0], np.cumsum(pesos)]) / pesos.sum() * (fim - ini)
    return [(p, cortes[i], cortes[i + 1]) for i, p in enumerate(palavras)]


def blocos(palavras, maximo=3):
    """Agrupa até 3 palavras por legenda, quebrando na pontuação."""
    bloco = []
    for p in palavras:
        bloco.append(p)
        if len(bloco) == maximo or re.search(r"[.,!?…]$", p[0]):
            yield bloco
            bloco = []
    if bloco:
        yield bloco


def ts(t):
    t = max(t, 0)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def main():
    ep = pathlib.Path(sys.argv[1])
    rot = json.loads((ep / "roteiro.json").read_text())
    g = ep / "gerado"
    tmp = g / "tmp"
    tmp.mkdir(exist_ok=True)
    from faster_whisper import WhisperModel
    modelo = WhisperModel("small", device="cpu", compute_type="int8")

    t = 0.0
    clipes, vozes, legendas, inicio_cena = [], [], [], {}
    for c in rot["cenas"]:
        cid = c["id"]
        video = g / f"video_{cid:02d}.mp4"
        dv = dur(video)
        # posiciona as falas
        pos = 0.15 if len(c["falas"]) > 1 else 0.0
        for i, f in enumerate(c["falas"]):
            a = g / f"voz_{cid:02d}_{i}.mp3"
            vozes.append((a, t + pos))
            for p, s, e in tempos_palavras(modelo, a, f["texto"]):
                legendas.append((p, t + pos + s, t + pos + e))
            pos += dur(a) + GAP
        dcena = max(dv, pos) + CAUDA
        if len(c["falas"]) > 1:            # clipe sem lip-sync (Veo): corta logo após a última fala
            dcena = min(dv, pos + CAUDA)
        saida = tmp / f"c{cid:02d}.mp4"
        sh("ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf",
           f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
           f"tpad=stop_mode=clone:stop_duration=3,setsar=1", "-t", f"{dcena:.3f}", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", str(saida))
        clipes.append(saida)
        inicio_cena[cid] = t
        t += dcena

    # cartão final: congela o último quadro
    ult = tmp / "fim.mp4"
    sh("ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", str(clipes[-1]), "-vf",
       f"tpad=stop_mode=clone:stop_duration={FIM},eq=brightness=-0.12:saturation=0.7", "-t", f"{FIM}",
       "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(ult))
    clipes.append(ult)
    total = t + FIM
    (tmp / "lista.txt").write_text("".join(f"file '{p.resolve()}'\n" for p in clipes))
    sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "lista.txt"),
       "-c", "copy", str(tmp / "video.mp4"))

    # ---- legendas ASS (palavra ativa em amarelo) ----
    ass = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
        "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, "
        "MarginR, MarginV, Encoding",
        "Style: Leg,Montserrat Black,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,1,0,1,7,4,2,60,60,610,1",
        "Style: Topo,Montserrat ExtraBold,46,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,4,0,1,4,2,8,60,60,150,1",
        "Style: Fim,Montserrat Black,110,&H0000E5FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,2,0,1,8,5,5,60,60,0,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    eventos = []
    for b in blocos(legendas):
        for i, (p, s, e) in enumerate(b):
            fim = b[i + 1][1] if i + 1 < len(b) else e + 0.12
            txt = " ".join((f"{{\\c{AMARELO}}}" if j == i else f"{{\\c{BRANCO}}}") + q.upper()
                           for j, (q, _, _) in enumerate(b))
            eventos.append([s, fim, txt])
    for i, ev in enumerate(eventos):           # nunca duas legendas na tela ao mesmo tempo
        if i + 1 < len(eventos):
            ev[1] = min(ev[1], eventos[i + 1][0])
        ass.append(f"Dialogue: 0,{ts(ev[0])},{ts(ev[1])},Leg,,0,0,0,,{ev[2]}")
    ass.append(f"Dialogue: 0,{ts(0)},{ts(2.6)},Topo,,0,0,0,,{{\\fad(150,300)}}{rot['serie']}  •  {rot['episodio']}")
    ass.append(f"Dialogue: 0,{ts(t + 0.1)},{ts(total)},Fim,,0,0,0,,{{\\fad(200,0)}}CONTINUA...\\N{{\\fs64\\c{BRANCO}}}PARTE 2 AMANHÃ")
    (tmp / "leg.ass").write_text("\n".join(ass) + "\n")

    # ---- áudio: vozes + trilha tensa sintetizada + impacto ----
    impacto = inicio_cena.get(next((c["id"] for c in rot["cenas"] if c.get("sfx") == "impacto"), -1))
    entradas, filtros, rotulos = [], [], []
    for k, (a, off) in enumerate(vozes):
        entradas += ["-i", str(a)]
        filtros.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(off*1000)}:all=1,volume=1.0[v{k}]")
        rotulos.append(f"[v{k}]")
    n = len(vozes)
    trilha = (f"aevalsrc='0.20*sin(2*PI*55*t)+0.13*sin(2*PI*82.4*t)+0.09*sin(2*PI*110*t)"
              f"+0.05*sin(2*PI*130.8*t)*(0.5+0.5*sin(2*PI*0.25*t))':s=48000:d={total:.2f}")
    filtros.append(f"{trilha},lowpass=f=900,tremolo=f=0.5:d=0.3,afade=t=in:d=1.5,afade=t=out:st={total-1.2:.2f}:d=1.2,"
                   f"aformat=channel_layouts=stereo,volume=0.32[trilha]")
    rotulos.append("[trilha]")
    if impacto is not None:
        filtros.append(f"aevalsrc='0.9*sin(2*PI*(48+60*exp(-8*t))*t)*exp(-3*t)':s=48000:d=1.6,"
                       f"lowpass=f=400,aformat=channel_layouts=stereo,adelay={int(impacto*1000)}:all=1[imp]")
        rotulos.append("[imp]")
    filtros.append(f"{''.join(rotulos)}amix=inputs={len(rotulos)}:normalize=0,"
                   f"loudnorm=I=-14:TP=-1:LRA=9,aresample=48000[mix]")
    sh("ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros), "-map", "[mix]",
       "-t", f"{total:.3f}", str(tmp / "audio.wav"))

    final = g / "final.mp4"
    sh("ffmpeg", "-v", "error", "-y", "-i", str(tmp / "video.mp4"), "-i", str(tmp / "audio.wav"),
       "-vf", f"ass={tmp / 'leg.ass'}", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
       "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
       "-shortest", str(final))
    print(f"ok: {final}  ({dur(final):.1f} s)")


if __name__ == "__main__":
    main()
