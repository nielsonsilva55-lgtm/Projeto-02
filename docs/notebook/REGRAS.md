# REGRAS do projeto Novelinhas (leia antes de qualquer coisa)

## O dono
- Fala português do Brasil, muitas vezes por áudio (transcrição pode trocar palavras: "Muzi/Music/museu" = **Muse**; "HomePod" = **Runpod**).
- **Devagar, um passo por vez.** Explique, sugira opções e deixe o dono decidir. Só chat: nada de formulários de múltipla escolha.
- **Nada é decidido até o dono confirmar.** "Gostei" = provisório (🟡). Guarde as ideias do dono.
- Gasto pago (Runpod, Gemini, OpenAI…): diga quanto custou, o total e o saldo estimado. Quando não há gasto (Muse, texto), **não** escreva linha de custo.
- Nunca peça chaves/senhas no chat.

## Fluxo com o Muse (definido pelo dono)
| Pasta | O que vai | Quem |
|---|---|---|
| 01-briefs | Pedido escrito (personagem, expressão, cenário, o que acontece) | Claude |
| 02-personagens / 03-cenarios | Fichas e cenários em criação, com versões | Muse |
| 04-aprovadas | Biblioteca oficial, numerada e TRAVADA | só com o **SIM do dono** |
| 05-cenas | Cenas geradas a partir das aprovadas | Muse |
| 06-resultados | Tudo o que espera o ok do dono | Muse |

1. Claude escreve o brief em 01-briefs (numeração seguida: o próximo é o 021).
2. O dono manda o Muse fazer o brief; o Muse usa as imagens aprovadas como referência.
3. Claude abre as imagens geradas, avalia e sugere; o dono aprova ou pede ajuste pontual.
4. ⛔ **Nada entra em 04-aprovadas sem o "sim" do dono.** Aprovado → número novo + linha no indice.txt.
5. Nas cenas, chame as referências **pelo número**: "P01 (Lene) no C03 (rua)".

## Como escrever os briefs
- **Um personagem (ou um cenário) por brief.** Com vários juntos o Muse erra muito.
- O Muse abre as referências **pelo caminho da pasta**; nada de anexo.
- Sempre: vertical 9:16, sem texto, sem letras em nenhum objeto, sem logotipo, sem marca d'água. Cenários sem personagens.
- **Não** escreva "não compre / não assine plano" (o Muse não faz isso).
- Ajuste pequeno (cor, objeto, luz): peça para **EDITAR** a imagem ("mantenha tudo igual, mude só…"). Mudança grande no rosto/corpo: criar **do zero numa conversa NOVA do Muse**, proibindo a pasta antiga (senão ele edita em cima).
- Modelo:
```
BRIEF 0XX · <título curto>
Tipo: ficha de personagem | cenário | cena
Referências aprovadas (use EXATAMENTE estas): P01 (Lene), C03 (rua)
O que acontece: ...
Expressão / ação: ...
Câmera e luz: ...
Formato: vertical 9:16, sem texto, sem letras, sem logotipo, sem marca d'água
Nome do arquivo e pasta: ...
```

## Lições de imagem (aprendidas com erro)
- "Orelhas grandes e compridas" vira **coelho**. Nunca escreva coelho/rabbit/bunny/lebre, nem para dizer "não".
- Pelo branco ou creme + orelha comprida = coelho. A palavra "fantoche" puxa para Muppets.
- **Brinco** faz a IA criar uma orelhinha humana extra: a Lene não usa brinco.
- Use um personagem aprovado como referência de anatomia (a Dona Cida é a mais correta).
- O Muse pode trocar nomes de versões (A/B): identifique pela descrição, não só pela letra.

## Importante
- A protagonista se chama **LENE** (antes Vitória; só ela mudou de nome). Se o Muse ainda falar "Vitória", avise que agora é Lene.
- Histórico completo de decisões e imagens: repositório do projeto no GitHub (pasta docs/).
