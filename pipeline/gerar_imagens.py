"""Gera fichas de personagem e imagens-chave de cada cena (OpenAI gpt-image).

Uso: python3 pipeline/gerar_imagens.py episodios/ep01-a-corrente [--so-personagens] [--cena N] [--forcar]

A chave vem de OPENAI_API_KEY; no ambiente cloud o proxy injeta a credencial.
"""
import argparse, base64, concurrent.futures as cf, json, os, pathlib, sys
import requests

API = "https://api.openai.com/v1"
MODELO = os.environ.get("IMAGE_MODEL", "gpt-image-2")
QUALIDADE = os.environ.get("IMAGE_QUALITY", "medium")
TAMANHO = "1024x1536"  # retrato; depois recortamos para 9:16
HEAD = {"Authorization": f"Bearer {os.environ.get('OPENAI_API_KEY', 'proxy')}"}


def salvar(resp, destino):
    if resp.status_code != 200:
        sys.exit(f"Erro {resp.status_code} em {destino.name}: {resp.text[:500]}")
    destino.write_bytes(base64.b64decode(resp.json()["data"][0]["b64_json"]))
    print("ok:", destino)


def ficha_personagem(rot, nome, pasta):
    destino = pasta / f"ref_{nome}.png"
    if destino.exists():
        return destino
    prompt = (f"{rot['estilo']}. Character reference sheet: full body standing pose, front view, "
              f"neutral expression, plain light grey studio background. {rot['personagens'][nome]['descricao']}")
    r = requests.post(f"{API}/images/generations", headers=HEAD, timeout=300, json={
        "model": MODELO, "prompt": prompt, "size": TAMANHO, "quality": QUALIDADE, "n": 1})
    salvar(r, destino)
    return destino


def cena(rot, c, pasta, forcar=False):
    destino = pasta / f"cena_{c['id']:02d}.png"
    if destino.exists() and not forcar:
        return destino
    descr = " ".join(f"{rot['personagens'][p]['descricao']}." for p in c["personagens"])
    prompt = (f"{rot['estilo']}. Scene: {c['imagem']}. Keep each character's face, hair, body and outfit "
              f"exactly as in the reference images. Characters: {descr}")
    files = [("image[]", (f"ref_{p}.png", open(pasta / f"ref_{p}.png", "rb"), "image/png"))
             for p in c["personagens"]]
    data = {"model": MODELO, "prompt": prompt, "size": TAMANHO, "quality": QUALIDADE, "n": "1"}
    r = requests.post(f"{API}/images/edits", headers=HEAD, files=files, data=data, timeout=300)
    salvar(r, destino)
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episodio")
    ap.add_argument("--so-personagens", action="store_true")
    ap.add_argument("--cena", type=int)
    ap.add_argument("--forcar", action="store_true")
    a = ap.parse_args()
    ep = pathlib.Path(a.episodio)
    rot = json.loads((ep / "roteiro.json").read_text())
    pasta = ep / "imagens"
    pasta.mkdir(exist_ok=True)

    with cf.ThreadPoolExecutor(4) as ex:
        list(ex.map(lambda n: ficha_personagem(rot, n, pasta), rot["personagens"]))
    if a.so_personagens:
        return
    cenas = [c for c in rot["cenas"] if a.cena in (None, c["id"])]
    with cf.ThreadPoolExecutor(5) as ex:
        list(ex.map(lambda c: cena(rot, c, pasta, a.forcar), cenas))


if __name__ == "__main__":
    main()
