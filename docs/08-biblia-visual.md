# 📚 Bíblia visual: como manter os personagens iguais em todos os vídeos

> 🟡 **Ideia do dono (13/12/2026), estrutura proposta, ainda não decidida.**
> Motivo: gerar cada cena com um prompt do zero **não mantém a fidelidade**. Por isso, cada personagem e cada cenário ganha **folhas de referência**, geradas uma vez, aprovadas e usadas em todas as cenas.

## Os nomes técnicos
| Nome | O que é | Para que serve |
|---|---|---|
| **Ficha mestre** (*character sheet*) | Personagem de frente, corpo inteiro, fundo neutro | Referência principal: tudo nasce dela |
| **Turnaround** ou **folha de modelo** (*model sheet*) | O mesmo personagem em 4 vistas lado a lado (frente, 3/4, perfil e costas), fundo neutro, mesma escala | Manter o rosto e o corpo quando a câmera está de lado ou de costas |
| **Folha de expressões** (*expression sheet*) | Grade de closes: neutra, feliz, rindo, triste, chorando, brava, chocada, desconfiada, falando | Manter o rosto nos closes emocionais, que são o coração da novelinha |
| **Folha de poses** (*pose sheet*) | Em pé, sentado, andando, apontando, mão na cintura, segurando o celular | Manter as proporções em ação |
| **DNA em texto** | Descrição fixa do personagem, colada em todos os prompts | Reforça o que a imagem de referência mostra |
| **Folha de cenário** (*location sheet*) | Cenário vazio: plano geral + 2 ou 3 ângulos | Manter a casa, o portão e o salão iguais em todas as cenas |
| **Storyboard** | 1 quadro por cena, com a fala e o movimento | Aprovar o episódio antes de animar (é na animação que se gasta) |

## Estrutura de pastas proposta
```
Novelinhas/
├── 00-identidade/        logo, paleta de cores, fontes, modelo de capa, vinheta
├── 01-estilo/            "DNA de estilo" (texto) + 3 ou 4 imagens que definem o visual do canal
├── 02-personagens/
│   └── tati/
│       ├── dna.txt             descrição fixa (idade, proporções, cores, roupa)
│       ├── ficha_mestre_v1.png
│       ├── turnaround_v1.png
│       ├── expressoes_v1.png
│       └── poses_v1.png
├── 03-cenarios/
│   └── cozinha-tati/     geral_v1.png · angulo2_v1.png · angulo3_v1.png
└── 04-episodios/
    └── arco01-pix-errado/
        ├── roteiro.md
        ├── storyboard/   um quadro por cena
        ├── cenas/        imagens finais
        ├── videos/       cenas animadas
        ├── audio/        vozes, trilha, efeitos
        └── final/        vídeo pronto para postar
```

## Ordem de trabalho
1. Decidir a **pele** (passo 5) e o **estilo** (passo 8): sem isso, nenhuma ficha é definitiva.
2. Para cada personagem: **DNA em texto → ficha mestre → aprovação do dono → turnaround → expressões → poses**.
3. Cenários fixos: uma folha de cenário para cada um.
4. Para cada episódio: **storyboard → cenas finais (sempre com as referências) → animação → montagem**.

## Regras de fidelidade
- Toda cena usa como referência a **ficha mestre + a vista ou expressão mais parecida** com a cena.
- Nomes de arquivo fixos, com versão (`_v1`, `_v2`); a versão aprovada fica marcada no `dna.txt`.
- Figurino fixo. Troca de roupa = nova ficha (ex.: Tati de festa).
- Personagem novo só entra em cena depois de ter a ficha aprovada.
- **Lição do teste 1 (Tati do Muse):** deixar **idade e proporções explícitas** no DNA, senão o estilo 3D "infantiliza" o personagem.
- Personagens **não humanos** (comida, objetos, plantas) costumam ficar **mais fiéis**: formas e cores simples são mais fáceis para a IA repetir do que rostos humanos.

## Histórico
- 13/12/2026: teste 1 do Muse (Tati ficha + cozinha) **aprovado pelo dono como teste de qualidade**. Os personagens ainda não estão definidos (a pele está em aberto).

> ✅ 13/12: o fluxo por pastas (briefs, aprovadas numeradas) está em `docs/12-fluxo-muse.md`.

## ✅ Como escrever os pedidos ao Muse (preferência do dono, 13/12/2026)
- ~~Um pedido só, com todos de uma vez~~ → ✅ **UM PERSONAGEM POR PEDIDO** (dono, 13/12/2026): com vários personagens juntos, vieram muitos erros e o dono teve de corrigir imagem por imagem. Um por vez, o Muse presta mais atenção.
- Quando houver anexo, identificar pela cor e por um detalhe ("Bárbara = a marrom de oncinha").
- Referências que já estão na pasta do notebook: o pedido manda o Muse **abrir pelo caminho**, sem o dono anexar.
- **Sem a frase "não compre / não assine plano"**: o dono confirmou que o Muse não faz isso.

## Lições das fichas do elenco (13/12/2026)
- "Orelhas grandes e compridas" faz a IA desenhar **coelho**. Descrever a anatomia (orelhas nas laterais, nariz de bolinha, boca larga, sem bigodes) e **proibir a palavra** no prompt resolveu 5 de 8.
- **Pelo branco ou creme + orelha comprida** é o caso mais difícil (ainda vira coelho).
- A palavra "fantoche" puxa o estilo para **Muppets**: mais adulto e expressivo.
- Melhor referência é **um personagem já aprovado** ("mesma anatomia do Seu Justino v2").
- Conferir sempre: a IA pode criar **dois pares de orelhas** (orelha humana + orelha comprida).
- **Editar × criar do zero:** com a ficha antiga anexada e "mantenha o resto", o Muse **edita** a imagem (muda 1 a 5% dos pixels). Ótimo para detalhe (nariz, cor de roupa). Para orelha, idade ou rosto, pedir **do zero**, sem anexar a ficha antiga, usando os personagens aprovados como modelo.
- **Brinco puxa orelha humana:** pedir brinco pode fazer a IA criar uma orelhinha humana para pendurá-lo. Na Lene: sem brincos.
- **"Do zero" na mesma conversa não basta:** o Muse ainda tem as imagens antigas e edita em cima delas (Lene v4 = 1,8% diferente da v3). Para recomeçar de verdade, **abrir uma conversa nova** e proibir a pasta do personagem.
