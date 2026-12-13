# Projeto-02: canal dark de "novelinhas" com IA

## Regras do dono do projeto
- **Gastos sempre visíveis:** toda vez que usar um serviço pago (Runpod, Gemini, OpenAI…), informe na resposta quanto custou aquela etapa, o total do episódio e o saldo estimado da conta. Registre cada gasto em `docs/custos.md`.
  - Quando nada pago for usado (ex.: Muse, trabalho só de texto), **não** escreva linha de custo na resposta: o dono já sabe que é zero.
- Pedidos ao Muse: **sem** a frase "não compre / não assine plano" (o dono confirmou que o Muse não faz isso). **Um personagem por pedido** (dono, 13/12: pedidos com vários vieram com muitos erros); nada de anexo quando o Muse puder abrir da pasta (ver `docs/08-biblia-visual.md`).
- **Fluxo com o Muse por pastas** (dono, 13/12): ver `docs/12-fluxo-muse.md`. Claude escreve briefs em `01-briefs`; ⛔ **nada entra em `04-aprovadas` sem o "sim" do dono**; nas cenas, chamar as referências pelo número (P01, C03). Índice: `docs/13-biblioteca-aprovada.md`.
- A protagonista se chama **LENE** (antes Vitória; só ela mudou de nome).
- O usuário fala português (Brasil) e costuma mandar mensagens por áudio: "HomePod" quase sempre quer dizer **Runpod**.
- Nunca peça chaves no chat: use o formulário seguro de credenciais.

## Como trabalhamos
- **Devagar, um passo por vez**, seguindo `docs/00-mapa-do-projeto.md`. Atualize o status do mapa a cada decisão.
- Conversa **só pelo chat**: explique, sugira opções e deixe o dono decidir. Nada de formulários de múltipla escolha.
- Nada é decidido até o dono confirmar; o que for só "gostei" fica como 🟡 provisório.
- O dono traz ideias próprias: guarde-as (ex.: `docs/03-ideias-identidade.md`) e incorpore.

## Estrutura
- `docs/00-mapa-do-projeto.md` – mapa de todos os passos até a produção (status de cada um).
- `docs/02-estrategia.md` – decisões tomadas; `docs/03-ideias-identidade.md` – banco de ideias.
- `docs/` – também a análise do vídeo de referência e o controle de custos.
- `episodios/<ep>/roteiro.json` – roteiro, personagens, vozes e prompts de cada cena.
- `episodios/<ep>/estado.json` – o que já foi gerado (URL + custo); evita pagar duas vezes.
- `pipeline/runpod_gerar.py` – gera fichas, cenas, vozes e vídeos na Runpod.
- `pipeline/montar.py` – monta o vídeo final (legenda, trilha, -14 LUFS).
