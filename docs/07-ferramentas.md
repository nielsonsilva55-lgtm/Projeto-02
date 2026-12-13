# Passo 16: ferramentas de produção

> 🟡 **Em estudo.** O dono quer usar **assinaturas** (custo fixo) em vez de pagar por uso na Runpod.
> ⚠️ Preços, créditos e disponibilidade no Brasil mudam com frequência: confirmar no site antes de assinar.

## Como funciona a divisão de trabalho
| Etapa | Quem faz | Com o quê |
|---|---|---|
| Roteiro | Claude | Aqui no chat |
| **Pacote de prompts** (descrição fixa de cada personagem + prompt de imagem e de animação de cada cena, prontos para copiar e colar) | Claude | Aqui no chat |
| Gerar imagens e animações | **O dono** | Na ferramenta assinada (Flow, ChatGPT…) |
| Enviar os arquivos | O dono | Anexando aqui no chat ou por uma pasta do notebook conectada |
| Montagem final: cortes, legenda palavra por palavra, telas de celular, cartões, trilha, efeitos, volume, versões por plataforma | Claude | Aqui (grátis, roda no servidor) |

> Assinatura ≠ API: ChatGPT Plus e Google AI Pro **não dão chave de API**. São usados pelo site ou app, à mão. Por isso o dono gera as imagens e os vídeos, e o Claude prepara e finaliza.

## Opções por assinatura

### ⭐ Google AI Pro (inclui o **Flow**): a opção mais completa num lugar só
- **Imagem:** Nano Banana (o mesmo modelo que manteve os personagens iguais no piloto).
- **Animação:** Veo 3.x no Flow, **com voz e boca sincronizada**, e "Ingredients" para manter os personagens.
- **Prós:** imagem, animação e voz numa assinatura só; foi a qualidade do piloto.
- **Contras:** o Flow funciona por **créditos mensais**, e vídeo com áudio gasta mais crédito. A voz do Veo pode variar entre cenas.
- O plano Ultra dá muito mais crédito, mas é bem mais caro.

### ChatGPT Plus
- **Imagem:** gerador de imagem do ChatGPT, bom para manter personagens enviando a imagem de referência.
- **Vídeo:** Sora, mas a disponibilidade no Brasil e os limites precisam ser confirmados.
- **Prós:** muita gente já assina; ótimo para fichas de personagem e cenas.
- **Contras:** a animação é limitada ou incerta; precisaria de outra ferramenta para animar.

### Ferramentas de animação com plano grátis ou barato (para animar imagens)
- **Kling, Hailuo (MiniMax), Vidu, PixVerse:** dão créditos grátis diários ou mensais (às vezes com marca d'água) e planos mensais baratos.
- O Kling tem **lip sync**: a boca acompanha um áudio enviado.

### Vozes
- **Veo (Flow):** a voz já sai junto com o vídeo.
- **ElevenLabs:** plano barato, vozes em português muito naturais e a mesma voz fixa por personagem.
- **Google AI Studio (Gemini TTS):** pode ter cota grátis.
- **CapCut:** vozes prontas, se o dono usar o app.

## Para testar antes de assinar (grátis, com limites)
- **App Gemini / Google AI Studio:** Nano Banana com limite diário.
- **Meta AI, Microsoft Designer / Bing Image Creator, Leonardo, Ideogram:** imagens grátis com limite.
- **Créditos grátis do Kling, Hailuo e Vidu:** para animar.

## Notebook do dono
- **Rodar IA no próprio notebook** (ComfyUI + Flux / Qwen-Image + Wan 2.2) só funciona com **placa de vídeo NVIDIA forte** (idealmente 12 GB de VRAM ou mais). Sem isso fica lento demais ou não roda. → *Pendente: o dono informar o modelo do notebook ou da placa de vídeo.*
- **Conectar uma pasta do notebook a esta conversa** (app Claude para desktop → Settings → Claude Code → Remote Control): o dono salva as imagens e vídeos na pasta, e o Claude lê direto, sem precisar anexar um por um. Útil quando forem muitos arquivos.

## O que o Claude consegue fazer sem custo nenhum
- Roteiro e pacote de prompts.
- Montagem completa, legenda, gráficos de celular, cartões, trilha sintetizada, efeitos e volume.
- **Movimento de câmera** (zoom, pan, tremida) em imagens paradas.

**Não consegue sem uma ferramenta de vídeo:** animar o personagem (boca, gestos). Isso exige um modelo de vídeo (Flow/Veo, Kling…) ou a Runpod.

## Recomendação inicial
1. **Testar de graça primeiro:** gerar 2 ou 3 cenas do "Pix errado" com o Nano Banana do app Gemini e animar com os créditos grátis do Kling ou do Hailuo.
2. Se a qualidade agradar, **assinar o Google AI Pro (Flow)** como ferramenta principal, porque cobre imagem, animação e voz.
3. A Runpod fica como reserva, para o que as assinaturas não fizerem bem (ex.: lip sync com a nossa voz fixa).
