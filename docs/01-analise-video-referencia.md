# Análise do vídeo de referência: "novelinha" com IA (formato vertical)

> Como foi feita: os dados técnicos vieram do arquivo (ffprobe). Os cortes de cena foram detectados automaticamente (ffmpeg, `scene > 0.15/0.3`). Gerei frames a cada 2 s e a cada 0,5 s, e recuperei o roteiro por OCR das legendas queimadas (Tesseract PT-BR, revisado à mão). O áudio foi analisado pelo sinal (volume, espectrograma, pausas).
> **Limite:** não consegui *ouvir* as vozes. O modelo de transcrição (Whisper) estava bloqueado na rede deste ambiente, então o timbre e a atuação das vozes ficaram de fora.

---

## 1. Ficha técnica

| Item | Valor medido | Comentário |
|---|---|---|
| Origem | TikTok (metadado `vid:` + marca d'água `@ofertasreiastk7`) | É um repost baixado, já com a compressão do TikTok |
| Resolução | 576 × 1024 (9:16) | Baixa por causa da recompressão. **Nós exportamos em 1080 × 1920** |
| FPS | 30 | Padrão |
| Duração | 74 s (71 s de conteúdo + 3 s de outro do TikTok) | Faixa ideal para Shorts/Reels/TikTok (60–90 s) |
| Cortes | 11 cortes fortes / ~15 contando os sutis | **Plano médio de ~6 s**, o que sugere clipes gerados com 5–6 s cada |
| Áudio | AAC estéreo 44,1 kHz, média −12,8 dB, pico 0 dB | Masterizado muito alto e comprimido. Tem uma trilha/ambiente contínua (~−26 dB nas pausas) que muda de cena para cena |
| Rótulo de IA | `aigc_label_type: 0` | O autor **não** marcou como conteúdo de IA |

## 2. Roteiro recuperado (decupagem)

| # | Tempo | Cenário | O que acontece (fala) | Função dramática |
|---|---|---|---|---|
| 1 | 0:00–0:06 | Quarto de tijolo aparente, cama de oncinha | Mãe no celular: *"Caiu o Bolsa Família! Pagar meu iPhone, fazer minha unha e comprar o vestido. Hoje tem forró na adega do Marquinhos. Ha ha ha."* | **Gancho**: apresenta a vilã e o conflito em 1 s |
| 2 | 0:06–0:12 | Mesmo quarto, close | Filho: *"Mãe, tô com fome."* Mãe: *"Come na escola ou vai na casa da tua avó. Lara…"* | Primeira injustiça (criança com fome) |
| 3 | 0:12–0:18 | Colchão no chão | Irmão: *"Por que a mãe dorme na cama grande e a gente no chão?"* Lara: *"Porque ela só pensa nela."* | Apresenta a heroína e fala o tema em voz alta |
| 4 | 0:18–0:24 | Loja de perfumes | *"Quero um Floratta."* Atendente: *"Vai ser presente, senhora?"* *"Presente pra mim mesma."* | Mãe gastando consigo |
| 5 | 0:24–0:29 | Banheiro | Lara lavando privada: *"Não é justo. Eu tô fazendo isso enquanto ela não trabalha."* | Esforço da heroína |
| 6 | 0:29–0:33 | Noite, lamparina, lata | *"Seiscentos e vinte… faltam só oitenta pro meu curso de enfermagem."* | **Plantio**: o sonho e o objeto (a lata) |
| 7 | 0:33–0:40 | Beco da favela, pôr do sol | Mãe: *"…e a janta? Tem um miojo no armário. Cuida do teu irmão, que eu volto só amanhã à tarde."* | Abandono |
| 8 | 0:40–0:46 | Salão de unha | *"Alongamento de novo, Kelly? Tá podendo, hein?"* *"Hoje eu tô rica, amiga. Capricha aí."* (**a lata aparece em cima da mesa**) | **Ironia dramática**: o público descobre antes da Lara |
| 9 | 0:46–0:52 | Quarto, lata vazia | *"Não, não, não…"* Irmão: *"A mãe mexeu aí ontem."* | Golpe emocional |
| 10 | 0:52–0:57 | Adega com neon | *"Marquinhos, traz mais um baldinho de Heineken… por favor."* | Esfregar o sal na ferida |
| 11 | 0:57–1:11 | Sala (confronto) | *"Cadê o meu dinheiro, mãe?"* … *"É meu, era o meu curso. Eu lavei privada seis meses por esse curso."* Mãe: *"Tu vai lavar privada a vida toda. Menina, para de sonhar."* | **Clímax sem resolução**: termina na frase mais cruel |
| — | 1:11–1:14 | Outro do TikTok | — | (marca d'água) |

**Ritmo:** ~180 palavras em 71 s (~2,5 palavras/s). É rápido, sem respiro, e quase toda cena tem fala.

## 3. Por que funciona: o motor narrativo

O roteiro segue uma fórmula muito precisa. **É ela que precisamos copiar, mais do que o tema.**

1. **Gancho em menos de 1 s:** a primeira frase já mostra quem é a vilã e o que ela quer. Não tem introdução nem título.
2. **Vilã sem nuance e vítima sem culpa:** o público sabe para quem torcer em 3 s.
3. **Escalada de injustiças, uma por cena:** fome, chão, perfume, privada, miojo. Cada cena de 6 s soma +1 de raiva.
4. **Plantio e pagamento com objeto físico:** a lata com R$ 620 (0:29) volta no salão (0:40) e depois vazia (0:46). Um objeto concreto faz o público *prever* a tragédia. Isso segura a retenção.
5. **Ironia dramática:** o espectador vê a lata no salão antes da Lara. É a técnica mais forte do vídeo.
6. **Final sem catarse:** a vilã vence com uma frase de efeito ("para de sonhar"). Isso gera **comentários** (raiva, "quero parte 2", "alguém denuncia") e **compartilhamento**, que são os sinais que o algoritmo mais premia.
7. **Linguagem real:** gírias regionais ("tua avó", "tá podendo", "baldinho", "adega"). Isso dá verossimilhança apesar do visual cartoon.

## 4. Visual: o que dá para replicar

- **Estilo:** 3D estilizado "tipo animação de estúdio" (olhos grandes, pele lisa, proporções caricatas), com iluminação cinematográfica quente e cenários *hiper-detalhados* de periferia (tijolo, fiação, neon de adega). O contraste entre o visual "fofo" e o drama pesado é parte do apelo.
- **Personagens fixos com "uniforme":** a mãe usa sempre camiseta vermelha, short jeans, coque e argolas. A Lara usa tranças e camiseta branca, e o irmão camiseta verde. **Figurino fixo é o principal truque de consistência**: mesmo quando o rosto muda entre as cenas, a roupa mantém a identidade.
- **Câmera parada e planos médios/abertos:** não há movimento de câmera. Isso **reduz artefatos de IA** e barateia a geração.
- **Animação sutil (image-to-video):** expressões, gestos, olhar e boca mexendo. Cada cena é uma imagem-chave animada em um clipe de 5–6 s.
- **Legenda:** tudo em CAIXA ALTA, fonte sans bem grossa (estilo Montserrat Black/Poppins ExtraBold), branca com contorno/sombra preta. Mostra 2–4 palavras por vez, com **a palavra-chave em amarelo**. É exatamente o template de "legenda automática com destaque" do CapCut.

### Defeitos (onde dá para fazer melhor)
- **O rosto da mãe muda bastante** entre as cenas (compare 0:18 com 0:52). O mesmo acontece com o irmão. Isso dá para resolver com folha de personagem e geração com referência.
- **Resolução final baixa** e marca d'água por cima da legenda.
- **Legenda a ~80% da altura:** no TikTok e no Shorts ela briga com a descrição e os botões. Melhor deixar entre 62–70% da altura.
- **Lip-sync aproximado:** a boca mexe, mas não acompanha as sílabas.
- **Sem identidade de série:** não tem nome da série, "Parte 1" nem chamada para a parte 2. Isso desperdiça o cliffhanger.
- **Áudio estourado** (pico em 0 dB). O ideal é −14 LUFS com pico em −1 dB.

## 5. Riscos do vídeo de referência (importante antes de copiar o tema)

O vídeo usa **política partidária** (camiseta do PT e o tema Bolsa Família) e um **estereótipo de classe/raça** (mãe negra e periférica beneficiária como "parasita") como acelerador de raiva. Isso engaja, mas para um canal que quer **monetizar** traz problemas:

- **YouTube (diretrizes para anunciantes):** conteúdo político polarizado e estereótipos sobre grupos tendem a receber **monetização limitada** ("ícone amarelo"). Também atraem **denúncias em massa**, que derrubam vídeos e canais novos.
- **Marcas reais** (logo da O Boticário, Floratta, Heineken): risco de reclamação de marca e de desmonetização. **Use marcas fictícias.**
- **Política de "conteúdo inautêntico/repetitivo" do YouTube:** canais de IA produzidos em massa com o mesmo template estão sendo desmonetizados. Precisamos de roteiro original e de variação real entre os episódios.
- **Repostar vídeo alheio** (como este, com marca d'água) é "conteúdo reutilizado" e não monetiza.
- **Rótulo de IA:** o TikTok exige marcar conteúdo gerado por IA. Marque sempre.

**Recomendação:** manter o motor (injustiça → plantio → ironia dramática → vilão vence → parte 2) e trocar o "combustível" político por conflitos universais. Exemplos: madrasta, sogra, patroa, irmão favorito, ex, herança, golpe de namorado, filho ingrato com mãe idosa, chefe abusivo. A raiva e os comentários continuam, e o canal fica monetizável e com vida longa.

## 6. Stack de ferramentas recomendada

> Os preços e as versões mudam rápido: confira na hora de assinar. A lista vai da mais prática para a mais avançada.

### 6.1 Roteiro
- **Claude / ChatGPT** com um *prompt-template* fixo: 11–13 cenas, ~180 palavras, um objeto plantado, uma cena de ironia dramática e um final sem resolução. Saída em JSON (cena, cenário, personagens, ação, fala, emoção). Esse JSON alimenta as etapas seguintes.

### 6.2 Personagens e imagens-chave (o mais importante para a qualidade)
- **Google Gemini "Nano Banana" (Gemini Image)**: é o melhor para manter o mesmo personagem entre cenas e editar imagens com texto ("agora ela está no salão de unha").
- **Midjourney** (com referência de personagem/omni-reference): é o mais bonito no estilo 3D cartoon.
- **ChatGPT (geração de imagem)** e **Flux Kontext**: boas alternativas para consistência e edição.
- **Processo:** primeiro crie uma **folha de personagem** (frente, 3/4, corpo inteiro, com o figurino fixo) para cada personagem recorrente. Depois gere cada cena *a partir das referências*. Nunca gere um personagem do zero a cada cena.

### 6.3 Animação (imagem → vídeo)
- **Kling** (bom custo-benefício, animação expressiva; tem lip-sync).
- **Hailuo / MiniMax** (clipes de 6 s, o que bate com o ritmo do vídeo de referência).
- **Google Veo 3** (gera **vídeo + voz + som ambiente + lip-sync** juntos. É o mais caro, mas elimina etapas).
- **Seedance (ByteDance)** e **Runway** como alternativas.
- **Agregadores** (uma assinatura com vários modelos): Freepik AI, Higgsfield, OpenArt, Krea.

### 6.4 Voz e lip-sync
- **ElevenLabs**: uma voz fixa por personagem (crie com "Voice Design"). Tem bom português brasileiro e controla emoção pelo texto.
- **Lip-sync** quando a voz vem separada: Kling Lip Sync, Hedra, Sync.so.

### 6.5 Montagem e legenda
- **CapCut** (o caminho mais rápido): legenda automática com o template de destaque amarelo, cortes e trilha.
- **Caminho automatizado** (o que podemos construir neste repositório): `ffmpeg` + **faster-whisper/WhisperX** (timestamps por palavra) para gerar legendas `.ass` estilo karaokê com destaque, montar os clipes e mixar o áudio sem editar à mão.

### 6.6 Trilha e efeitos sonoros
- Biblioteca de Áudio do YouTube e Pixabay (grátis), Epidemic Sound (pago, licença para canal).
- Use uma trilha dramática baixa (−20 a −26 dB sob as vozes) e um *hit* ou *riser* nos momentos-chave (lata vazia, frase final).

### 6.7 Caminho open-source/local (só com GPU de ≥16–24 GB de VRAM)
- `comfyanonymous/ComfyUI`: orquestra imagem e vídeo localmente.
- `Wan-Video/Wan2.1` / `Wan2.2`: modelo aberto de imagem→vídeo.
- LoRAs de estilo 3D cartoon no **Civitai** (para modelos Flux/SDXL).
- `KwaiVGI/LivePortrait`: animação facial a partir de imagem.

### 6.8 Repositórios úteis para automação
- `SYSTRAN/faster-whisper` e `m-bain/whisperX`: transcrição com tempo por palavra (legendas).
- `harry0703/MoneyPrinterTurbo`: pipeline pronto de vídeos curtos (bom para estudar a estrutura).
- `remotion-dev/remotion`: edição de vídeo por código (templates de legenda e abertura).
- `Zulko/moviepy`: montagem em Python.

### 6.9 Skills / automações com Claude
- Uma **skill de roteiro** neste repositório (`.claude/skills/roteiro-novelinha/`) com a fórmula da seção 3, regras de linguagem e saída JSON padronizada.
- Um **gerador de prompts**: transforma o JSON do roteiro em prompts de imagem (com referências) e prompts de animação por cena.
- Um **montador**: junta os clipes, as vozes, a trilha e as legendas, e exporta em 1080 × 1920 a −14 LUFS.

## 7. Pipeline proposto (por episódio)

1. **Roteiro** (Claude + template) → JSON com 11–13 cenas.
2. **Folhas de personagem** (só na primeira vez; depois reaproveita).
3. **Imagens-chave** por cena, usando as referências (Nano Banana / Midjourney).
4. **Animação** de cada imagem em 5–6 s (Kling / Hailuo, ou Veo 3 se quiser a voz junto).
5. **Vozes** (ElevenLabs, uma por personagem) + lip-sync se necessário.
6. **Montagem**: cortes secos, trilha, SFX e legenda com destaque a 62–70% da altura.
7. **Exportação** em 1080 × 1920, 30 fps, −14 LUFS, com o nome da série e "Parte X" no começo e a chamada para a parte 2 no final.
8. **Publicação**: rótulo de IA, título com o conflito ("Ela gastou o dinheiro do curso da filha…") e capa com o rosto da vilã.

**Estimativa inicial:** 1–3 h por episódio no começo, caindo bastante com o pipeline automatizado. O custo depende muito da ferramenta de vídeo e de quantas vezes for preciso regerar. Veo 3 é a opção mais cara, Kling e Hailuo as mais em conta.

## 8. Próximos passos sugeridos
1. Definir 2–3 "universos" de conflito (ex.: madrasta, sogra, patroa) e os personagens fixos de cada um.
2. Criar a skill de roteiro e o template JSON.
3. Gerar as folhas de personagem do primeiro universo.
4. Produzir um piloto de 60–75 s e comparar com esta referência.
5. Automatizar a montagem e a legenda (ffmpeg + whisper) neste repositório.
