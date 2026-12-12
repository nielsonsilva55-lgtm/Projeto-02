"""Gera um episódio com os Public Endpoints da Runpod.

Etapas (cada uma salva em <episodio>/estado.json, então rodar de novo não paga duas vezes):
  refs    fichas de personagem         Seedream 4.0 T2I        ~US$ 0,03/img
  cenas   imagem-chave de cada cena    Nano Banana 2 Edit      ~US$ 0,09/img
  vozes   uma fala por chamada         Minimax Speech 02 HD    ~US$ 0,05/1000 caracteres
  videos  fala única  -> InfiniteTalk (lip-sync)               US$ 0,25-0,50/vídeo
          várias falas -> Veo 3.1 Fast I2V sem áudio            US$ 0,10/s

Uso: python3 pipeline/runpod_gerar.py episodios/ep01-a-corrente [etapa ...] [--refazer cena_03 ...]
A chave é injetada pelo proxy do ambiente cloud; fora dele, defina RUNPOD_API_KEY.
"""
import argparse, concurrent.futures as cf, json, os, pathlib, sys, threading, time
import requests

BASE = "https://api.runpod.ai/v2"
HEAD = {"Authorization": f"Bearer {os.environ.get('RUNPOD_API_KEY', 'proxy-injected')}"}
LOCK = threading.Lock()


def rodar(endpoint, entrada, limite=2400):
    r = requests.post(f"{BASE}/{endpoint}/run", headers=HEAD, json={"input": entrada}, timeout=60)
    if r.status_code >= 300:
        raise RuntimeError(f"{endpoint}: HTTP {r.status_code} {r.text[:300]}")
    job = r.json()["id"]
    t0 = time.time()
    while time.time() - t0 < limite:
        time.sleep(4)
        s = requests.get(f"{BASE}/{endpoint}/status/{job}", headers=HEAD, timeout=60).json()
        if s.get("status") == "COMPLETED":
            return s["output"]
        if s.get("status") in ("FAILED", "CANCELLED", "TIMED_OUT"):
            raise RuntimeError(f"{endpoint}: {s.get('status')} {str(s.get('error') or s)[:400]}")
    raise RuntimeError(f"{endpoint}: tempo esgotado (job {job})")


class Episodio:
    def __init__(self, pasta):
        self.pasta = pathlib.Path(pasta)
        self.rot = json.loads((self.pasta / "roteiro.json").read_text())
        self.arq_estado = self.pasta / "estado.json"
        self.estado = json.loads(self.arq_estado.read_text()) if self.arq_estado.exists() else {}
        (self.pasta / "gerado").mkdir(exist_ok=True)

    def item(self, chave, endpoint, entrada, ext):
        """Executa uma geração uma única vez; baixa o arquivo e guarda URL + custo."""
        if chave in self.estado:
            return self.estado[chave]
        print(f"-> {chave} ({endpoint})", flush=True)
        out = rodar(endpoint, entrada)
        url = out["result"] if isinstance(out, dict) else out
        destino = self.pasta / "gerado" / f"{chave}.{ext}"
        destino.write_bytes(requests.get(url, timeout=300).content)
        reg = {"url": url, "arquivo": str(destino.relative_to(self.pasta)),
               "custo": out.get("cost") if isinstance(out, dict) else None}
        with LOCK:
            self.estado[chave] = reg
            self.arq_estado.write_text(json.dumps(self.estado, indent=2, ensure_ascii=False))
        print(f"   ok {chave}  US$ {reg['custo']}", flush=True)
        return reg

    # ---- etapas ----
    def refs(self):
        def um(nome):
            p = self.rot["personagens"][nome]
            prompt = (f"{self.rot['estilo']}. Character reference sheet, single character, full body standing, "
                      f"front view, neutral friendly expression, plain light grey studio background. {p['descricao']}")
            return self.item(f"ref_{nome}", "seedream-v4-t2i",
                             {"prompt": prompt, "size": "1024*1536", "negative_prompt": "text, watermark, multiple characters"},
                             "png")
        paralelo(um, self.rot["personagens"])

    def cenas(self):
        def um(c):
            refs = [self.estado[f"ref_{p}"]["url"] for p in c["personagens"]]
            nomes = ", ".join(f"image {i+1} is {p.capitalize()}" for i, p in enumerate(c["personagens"]))
            prompt = (f"Create a new scene using the characters from the reference images ({nomes}). "
                      f"Keep each character's face, hair, skin tone, body and outfit exactly the same. "
                      f"Scene: {c['imagem']}. Style: {self.rot['estilo']}.")
            return self.item(f"cena_{c['id']:02d}", "google-nano-banana-2-edit",
                             {"images": refs, "prompt": prompt, "aspect_ratio": "9:16", "resolution": "1k",
                              "output_format": "png"}, "png")
        paralelo(um, self.rot["cenas"])

    def vozes(self):
        tarefas = [(c, i, f) for c in self.rot["cenas"] for i, f in enumerate(c["falas"])]
        def um(t):
            c, i, f = t
            p = self.rot["personagens"][f["personagem"]]
            return self.item(f"voz_{c['id']:02d}_{i}", "minimax-speech-02-hd",
                             {"prompt": f["texto"], "voice_id": p["voz_runpod"], "emotion": f.get("emocao", p.get("emocao", "neutral")),
                              "speed": p.get("velocidade", 1.0), "pitch": p.get("tom", 0)}, "mp3")
        paralelo(um, tarefas)

    def videos(self):
        def um(c):
            img = self.estado[f"cena_{c['id']:02d}"]["url"]
            if len(c["falas"]) == 1:
                fala = c["falas"][0]
                return self.item(f"video_{c['id']:02d}", "infinitetalk", {
                    "image": img, "audio": self.estado[f"voz_{c['id']:02d}_0"]["url"], "size": "720p",
                    "prompt": f"3D cartoon character {fala['personagem']} talking expressively, natural head and hand gestures, "
                              f"subtle body movement, static camera. {c.get('acao_video', '')}"}, "mp4")
            return self.item(f"video_{c['id']:02d}", "google-veo3-1-fast-i2v", {
                "image": img, "aspect_ratio": "9:16", "duration": 6, "resolution": "720p", "generate_audio": False,
                "prompt": c.get("acao_video", "Characters talk to each other with natural gestures, static camera."),
                "negative_prompt": "camera movement, text, subtitles, extra characters, morphing faces"}, "mp4")
        paralelo(um, self.rot["cenas"])


def paralelo(fn, itens):
    with cf.ThreadPoolExecutor(5) as ex:
        futs = [ex.submit(fn, x) for x in itens]
        erros = [str(f.exception()) for f in futs if f.exception()]
    if erros:
        sys.exit("Falhas:\n" + "\n".join(erros))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episodio")
    ap.add_argument("etapas", nargs="*", default=["refs", "cenas", "vozes", "videos"])
    ap.add_argument("--refazer", nargs="*", default=[], help="chaves para regerar, ex.: cena_03 video_03")
    a = ap.parse_args()
    ep = Episodio(a.episodio)
    for k in a.refazer:
        ep.estado.pop(k, None)
    for etapa in a.etapas:
        getattr(ep, etapa)()
    total = sum((v.get("custo") or 0) for v in ep.estado.values())
    print(f"Custo acumulado do episódio: US$ {total:.2f}")


if __name__ == "__main__":
    main()
