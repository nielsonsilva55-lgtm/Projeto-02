# 🗺️ Mapa do projeto: do zero até a produção

> **Como usar:** seguimos **um passo por vez**, de cima para baixo. Cada passo diz o que decidir e as opções principais. Só gastamos crédito (Runpod) na Fase 6.
>
> Legenda: ✅ decidido · 🟡 em andamento / provisório · ⬜ pendente

---

## Fase 0: Base técnica e conhecimento (já feito)
| Passo | O que foi feito | Status | Onde está |
|---|---|---|---|
| 0.1 | Análise do vídeo de referência | ✅ | `docs/01-analise-video-referencia.md` |
| 0.2 | Teste técnico: piloto "A Madrasta" (28 s, US$ 2,13) | ✅ | `episodios/ep01-a-corrente/` |
| 0.3 | Pesquisa de mercado: o que viraliza, quanto paga, riscos | ✅ | `reports/Novelinhas com IA que viralizam.md` |
| 0.4 | Controle de gastos | ✅ | `docs/custos.md` |

---

## Fase 1: Direção do canal (o "quê" e o "para quem")
| Passo | O que decidir | Opções principais | Status |
|---|---|---|---|
| 1 | **Objetivo** | Monetização · vendas · os dois · testar | ✅ Monetização |
| 2 | **Plataformas** | YouTube, TikTok, Instagram/Facebook, Kwai | ✅ Todas |
| 3 | **Público** | Mulheres 25–55 · jovens · religioso · amplo | ✅ Amplo |
| 4 | **Nicho / formato** | A) Novela de bairro · B) O Disfarce (karma) · C) Novelão diário · D) Bichos | ✅ **Elenco fixo + histórias soltas em arcos de 3 partes.** Base inicial no bairro (🟡 provisória), expansível para outros lugares |
| 5 | **Universo / "pele"** | Humanos · criaturas · objetos/comida personificados | ✅ **Mundo de criaturas de pelúcia inventadas** (qualidade de cinema, referência Lorax/Illumination, sem copiar), num bairro normal brasileiro · padaria descartada para fora (só inspiração interna) · sacadas v2 em estudo · `docs/10-universo-criaturas.md` · histórico dos testes em `docs/testes/` |
| 6 | **Tom das histórias** | Drama puro · drama com humor · suspense ("quem foi?") · mistura | ✅ **Drama com humor como base + arcos de suspense de vez em quando** |

## Fase 2: Identidade (a "cara" do canal)
| Passo | O que decidir | Opções / observações | Status |
|---|---|---|---|
| 7 | **Nome do canal e da série** | Nome curto, fácil de buscar, livre como @ nas 4 plataformas. **A marca é o nome da espécie/mundo** (como Smurfs) | 🟡 **espécie ✅ ORELHUDOS** (13/12) · **mundo ✅ Vila do Fuzuê** (13/12) · conferir @ nas plataformas |
| 8 | **Identidade visual** | Estilo de arte, cores, logo, vinheta de abertura, capa, fonte e cor da legenda | ⬜ (o dono está desenvolvendo a parte gráfica) |
| 9 | **Elenco fixo** ("bíblia" dos personagens) | Nome, personalidade, visual, figurino fixo, voz, bordão de cada um. Cada um com ficha mestre, turnaround, expressões e poses em fundo neutro | 🟡 **nomes ✅** (Lene, Bárbara, Dona Cida, Seu Justino, Dona Zuzu, Romeu, Bento + reservas Dona Fortunata e Graça) · ✅ **fichas mestre 9 de 9** (Lene, Dona Cida, Seu Justino, Dona Zuzu, Bárbara, Romeu, Dona Fortunata, Bento, Graça), 13/12 · turnaround, expressões e poses ficam para a bíblia visual · um personagem por pedido · lista em `docs/09-elenco.md` · `docs/09-elenco.md` · método 🟡 em `docs/08-biblia-visual.md` (ideia do dono) |
| 10 | **Cenários fixos** (o "mapa do bairro") | Ex.: casa da família, padaria, salão, feira, escola, igreja/praça, mansão do rico. Cada um com folha de cenário (vários ângulos) | 🟡 **em andamento** (13/12) · proposta de lugares em `docs/11-cenarios.md` · visual ✅ **mistura** (bairro brasileiro + jeito fantoche) · pedido 11: vista geral da vila · ✅ rua + portão da Bárbara (v2) · ✅ salão da Zuzu (v2) · ✅ casa da Lene · ✅ praça (dia + festa) · **todos os lugares do Arco 1 prontos** · agora: fechar a vista geral |
| 11 | **Vozes e narração** | Só diálogo · narrador + diálogo. Provedor: Minimax (Runpod) · Gemini · outro. Teste de vozes antes | ⬜ (o dono não gostou da narração do piloto) · 🟡 13/12: dono pensa em **Gemini TTS** para ter mais vozes (o Muse tem 5 femininas e o elenco tem 6 mulheres). Antes: perguntar ao Muse se ele anima com áudio de fora (boca sincronizada). Chave do Gemini **não** vai para o Muse: fica no formulário seguro e o Claude gera as falas |

## Fase 3: Fórmula do roteiro (o "como contar")
| Passo | O que decidir | Opções / observações | Status |
|---|---|---|---|
| 12 | **Estrutura do arco** | 3 partes: injustiça → descoberta → karma; 65–90 s cada; o que acontece em cada segundo | ✅ estrutura base aprovada (gancho "começar pelo fim") · plano de testes em `docs/04-formula-arco.md` |
| 13 | **Gatilhos e regras** | O que prende (injustiça, ironia dramática, objeto plantado) e o que evitar (pedir comentário, política, marcas reais, violência, cara infantil) | ✅ gatilhos: injustiça + ironia dramática + karma · linhas vermelhas revisadas (marcas e política liberadas no início, com cuidados) · `docs/05-gatilhos-regras.md` |
| 14 | **Banco de histórias** | Lista de 10–20 ideias de arcos: as suas e as minhas | ✅ favoritas: Pix errado, anel da patroa, bolo da noiva, foto da Vó (banco aberto a novas ideias) · `docs/06-banco-de-historias.md` |
| 15 | **Modelo de roteiro** | Formato padrão (já existe a base em JSON) + "skill" de roteiro para acelerar | 🟡 roteiro de exemplo escrito: `episodios/arco01-pix-errado/roteiro.md`, aguardando revisão do dono |

## Fase 4: Planejamento da produção (ainda sem gastar)
| Passo | O que decidir | Opções / observações | Status |
|---|---|---|---|
| 16 | **Ferramentas de cada etapa** | Imagem (Nano Banana) · animação (InfiniteTalk / Veo / outra) · voz · trilha | 🟡 assinaturas em vez de pagar por uso · **teste grátis Gemini + Kling em andamento** · **Muse gera imagens: qualidade ✅ aprovada pelo dono (teste 1)** · ✅ **Muse aprovado pelo dono (13/12): imagem, animação e voz** (`docs/testes/teste-animacao-voz.md`) (`episodios/arco01-pix-errado/teste-gratis-prompts.md`) · opções em `docs/07-ferramentas.md` |
| 17 | **Qualidade x custo** | 480p barato · 720p/1080p mais caro; quantas cenas animadas por episódio | ⬜ |
| 18 | **Orçamento** | Teto mensal, custo-alvo por episódio, quanto aguentar sem receita (~90 dias) | ⬜ |
| 19 | **Trilha e efeitos** | Biblioteca grátis (YouTube, Pixabay) ou paga (Epidemic) | ⬜ |

## Fase 5: Preparação para publicar
| Passo | O que fazer | Observações | Status |
|---|---|---|---|
| 20 | **Criar as contas** | Mesmo nome e foto nas 4 plataformas; bio; marcar "não é para crianças"; rótulo de IA | ⬜ |
| 21 | **Calendário** | Quantos episódios por semana e em que horários | ⬜ |
| 22 | **Padrão de título, capa e hashtags** | Por plataforma | ⬜ |
| 23 | **Metas dos primeiros 90 dias** | Quem passa dos 3 primeiros segundos, quem assiste até o fim, comentários por mil views | ⬜ |
| 24 | **Compilações longas no YouTube** | Juntar cada arco num vídeo longo | ⬜ |

## Fase 6: Produção de verdade (aqui começa o gasto)
| Passo | O que fazer | Status |
|---|---|---|
| 25 | Produzir o **Arco 1** (3 partes) | ⬜ |
| 26 | Revisar juntos e ajustar (vozes, ritmo, visual) | ⬜ |
| 27 | Publicar, medir e ajustar; depois repetir com o próximo arco | ⬜ |

---

> 🔀 **13/12/2026 (noite): o trabalho passou para a pasta do notebook** (`Área de Trabalho\claude novelas\Novelinhas\Novelinhas`), com uma sessão local do Claude Code e o Muse vigiando a 01-briefs a cada 2 min. **A fonte da verdade agora é o CONTEXTO.md / REGRAS.md de lá.** Este repositório fica como histórico até 13/12 (último estado conhecido: C09 = vila ao entardecer aprovada; brief 021 corrige Fechamento e karma).

### 👉 Plano até a construção (combinado em 13/12/2026)
O Muse está aprovado (imagem, animação e voz). Agora a estrutura é terminada **antes** de mandar o Muse produzir:
1. ~~Passo 5: universo~~ ✅ Orelhudos na Vila do Fuzuê (padaria descartada)
2. ~~Passo 9: elenco fixo~~ ✅ 9 fichas mestre aprovadas (13/12)
3. **Passo 10: cenários fixos** ← agora
4. **Passo 11: vozes** (uma voz oficial do Muse por personagem)
5. **Passos 7 e 8: nome e identidade visual** (com a parte gráfica do dono)
6. **Bíblia visual** (fichas em fundo branco, turnaround, expressões, cenários) + ✅ **pastas compartilhadas** no notebook (fluxo fechado pelo dono em 13/12: `docs/12-fluxo-muse.md`; biblioteca numerada em `docs/13-biblioteca-aprovada.md`, aguardando o sim)
7. Produção do Arco 1
