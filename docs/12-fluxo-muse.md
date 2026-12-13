# 🔁 Fluxo de trabalho com o Muse por pastas (definido pelo dono, 13/12/2026)

> ✅ Processo fechado pelo dono com o Muse. Objetivo: **constância** de personagem e cenário.
> Pastas no notebook do dono, dentro de `Documentos\Novelinhas\`.

## As pastas
| Pasta | O que vai lá | Quem escreve |
|---|---|---|
| `01-briefs` | O pedido escrito: personagem, expressão, cenário, o que acontece | **Claude** |
| `02-personagens` | Fichas em criação, com versões | Muse |
| `03-cenarios` | Cenários em criação, com versões | Muse |
| `04-aprovadas` | **Biblioteca oficial de referência**: só o que o dono aprovar, **numerado e travado** | Só com o **sim do dono** |
| `05-cenas` | Cenas geradas a partir das imagens aprovadas | Muse |
| `06-resultados` | O que foi gerado, esperando a aprovação do dono | Muse |

## Onde o Muse salva (✅ confirmado pelo dono)
Fichas e cenários novos → `02` / `03`; cenas → `05`; tudo o que espera o ok do dono aparece em `06`.

## O fluxo
1. Claude escreve o **brief** em `01-briefs`.
2. O Muse gera **usando as imagens aprovadas como referência** e salva o resultado.
3. O dono aprova ou pede **ajuste pontual**.
4. Aprovado → entra **numerado** em `04-aprovadas`.
5. Na animação, Claude chama **pelos números** (ex.: "Lene P01 no cenário C03") e o Muse puxa exatamente essas imagens, sem reinventar o personagem.

## Regras
- ⛔ **Nada entra em `04-aprovadas` sem o "sim" do dono.** Gostar no chat não basta: o dono diz sim para a lista do que entra.
- Número aprovado é **travado**: nunca se troca a imagem de um número. Se um personagem mudar, ganha um número novo e o antigo fica marcado como aposentado no índice.
- A protagonista é **LENE** (antes Vitória). Só ela mudou de nome.
- Enquanto Claude não estiver conectado ao notebook, os briefs continuam indo pelo chat (e ficam guardados em `docs/pedidos-muse/`).

## ✅ Numeração (aprovada pelo dono, 13/12/2026)
- **P** = personagem (P01, P02…), **C** = cenário (C01, C02…). A letra evita confusão quando a cena cita os dois: "P01 no C03".
- Nome do arquivo: número + nome, ex.: `P01-lene.png`, `C03-rua.png`.
- Um índice (`04-aprovadas/indice.md`) lista número → o que é → de qual arquivo veio → data do sim. Cópia no projeto: `docs/13-biblioteca-aprovada.md`.

## 🟡 Modelo de brief (proposta do Claude)
```
BRIEF 021 · <título curto>
Tipo: ficha de personagem | cenário | cena
Referências aprovadas (use EXATAMENTE estas): P01 (Lene), C03 (rua)
O que acontece: ...
Expressão / ação: ...
Câmera e luz: ...
Formato: vertical 9:16, sem texto, sem letras, sem logotipo, sem marca d'água
Nome do arquivo: ...
```
Regras que continuam: um personagem (ou um cenário) por brief; o Muse abre as referências pela pasta, sem anexo.
