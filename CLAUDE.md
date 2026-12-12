# Projeto-02: canal dark de "novelinhas" com IA

## Regras do dono do projeto
- **Gastos sempre visíveis:** toda vez que usar um serviço pago (Runpod, Gemini, OpenAI…), informe na resposta quanto custou aquela etapa, o total do episódio e o saldo estimado da conta. Registre cada gasto em `docs/custos.md`.
- O usuário fala português (Brasil) e costuma mandar mensagens por áudio: "HomePod" quase sempre quer dizer **Runpod**.
- Nunca peça chaves no chat: use o formulário seguro de credenciais.

## Estrutura
- `docs/` – análise do vídeo de referência e controle de custos.
- `episodios/<ep>/roteiro.json` – roteiro, personagens, vozes e prompts de cada cena.
- `episodios/<ep>/estado.json` – o que já foi gerado (URL + custo); evita pagar duas vezes.
- `pipeline/runpod_gerar.py` – gera fichas, cenas, vozes e vídeos na Runpod.
- `pipeline/montar.py` – monta o vídeo final (legenda, trilha, -14 LUFS).
