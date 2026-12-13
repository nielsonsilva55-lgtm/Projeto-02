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

## Automação pelo navegador (Claude operando o Gemini e o Kling)
É possível o Claude operar o navegador do notebook do dono: colar prompts, anexar as fichas, gerar e baixar, sem o dono fazer um por um.
- **Como:** com o **app Claude para desktop** (Windows/Mac) no notebook, que tem navegador próprio e controle do computador, e/ou com a extensão **Claude in Chrome**, que age no Chrome já logado no Gemini e no Kling. Para esta conversa usar o notebook: no app, **Settings → Claude Code → Remote Control**, adicionar uma pasta (ex.: "Novelinhas"). Outra opção é trabalhar direto numa sessão aberta no notebook.
- **Requisitos:** notebook ligado e com o app aberto; o dono faz o login nos sites (o Claude não digita senha) e autoriza cada site na primeira vez.
- **Limites:**
  - não é mais rápido que uma pessoa, só tira o trabalho manual;
  - os limites grátis continuam valendo;
  - captcha ou verificação podem exigir o dono;
  - alguns sites limitam uso automatizado, então usar com moderação para não arriscar a conta.
- **Bônus:** os arquivos baixados ficam na pasta do notebook, e o Claude monta o vídeo direto, sem anexar nada.
- **Status:** ainda não configurado (nenhuma pasta conectada em 13/12/2026).

## 🟡 Plano atual (13/12/2026): zero investimento novo
O dono já tem **ChatGPT Plus** (com Codex), **Claude** e o **Muse** (agente que controla o navegador no Windows; testado e funcionando). Não quer assinar Flow nem Kling agora.

| Papel | Quem / o quê |
|---|---|
| Roteiro, prompts, montagem, legenda, som, controle de custos | **Claude** |
| Gerar **imagens** (principal) | **Muse** (gerador próprio, sem custo por imagem; qualidade ✅ aprovada pelo dono no teste de 13/12) ou **ChatGPT Plus** (já pago; bom para manter personagens com imagem de referência) |
| Gerar imagens (comparação / reserva) | **Gemini grátis** (Nano Banana, limite diário) |
| **Animar** as imagens | **Kling grátis** (créditos grátis); reserva: Hailuo/Vidu grátis; verificar se o **Sora** aparece no ChatGPT Plus |
| **Operar o navegador** (colar prompts, baixar, organizar a pasta) | **Muse**, no notebook |
| Login nos sites, aprovações, **escolher as melhores imagens** | **O dono** |
| Vozes | Pendente (Passo 11). Opção barata: os ~US$ 7,84 que sobraram na Runpod (voz custa centavos) |

**Como os arquivos chegam ao Claude:** o Muse salva tudo em `Documentos/Novelinhas`, e depois o dono (ou o Muse) **anexa os arquivos nesta conversa** pelo navegador do notebook (claude.ai). No futuro, a pasta pode ser conectada direto, pelo app do Claude com Remote Control.

**Cuidados com o Muse:**
- ele usa os sites já logados pelo dono e nunca recebe senha;
- não compra nem assina nada;
- não muda configurações;
- trabalha com o dono olhando, pelo menos no começo.
