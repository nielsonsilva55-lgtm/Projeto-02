# 🧪 Animação + voz no Muse: 13/12/2026

> Base provisória 🟡: **criatura V2** (`docs/testes/teste-estilo/criatura_v2_cena.png`), sugestão do Claude. O dono seguiu para este passo sem escolher formalmente.
> O que se testa: o Muse **anima** a imagem mantendo a personagem? Faz **voz em português do Brasil** natural? Faz a **boca acompanhar a fala**?

## Prompt enviado ao Muse (mandar junto a imagem criatura_v2_cena.png)
```
Agora quero testar VÍDEO e VOZ com esta imagem (criatura_v2_cena.png). A personagem precisa continuar exatamente igual: mesmo rosto, cachos lilás, bandana amarela, orelhas, roupa e cozinha.

CENA (6 a 10 segundos, vertical 9:16): ela olha a tela do celular, os olhos vão se arregalando, as orelhas caem de susto, ela leva a mão ao peito e fala, desesperada e indignada, mexendo a boca em sincronia com a fala:
"Não... não, não, não! Eu mandei o Pix pra Kelly?!"
Câmera parada ou aproximando devagar. Movimentos naturais, sem deformar mãos, rosto nem celular.

VOZ: mulher adulta brasileira de uns 28 anos, sotaque brasileiro natural (não de Portugal), voz um pouco aguda e expressiva, tom de choque que vira indignação, estilo dublagem de filme de animação.

Me entregue 3 arquivos na pasta Documentos/Novelinhas/teste-video:
1. tati_video_com_voz.mp4: o vídeo com a fala e a boca sincronizada (se conseguir);
2. tati_video_sem_voz.mp4: só a animação, sem áudio;
3. tati_voz.mp3: só a fala, em arquivo de áudio.

Depois me responda:
1. Qual ferramenta ou modelo você usou para o vídeo e para a voz?
2. Resolução, duração e quadros por segundo do vídeo. Tem marca d'água?
3. Quanto do meu limite semanal isso consumiu?
4. Quais outras vozes femininas e masculinas em português do Brasil você tem?
5. Consegue repetir a MESMA voz em vários vídeos diferentes (para a personagem ter sempre a mesma voz)?

Não compre, não assine e não ative nenhum plano pago.
```

## Como avaliar
- A personagem **continua igual** do começo ao fim do vídeo?
- A **boca acompanha** a fala?
- A voz soa **brasileira e natural**, com emoção, sem cara de robô?
- Mãos, celular e orelhas **sem deformar**?
- O vídeo prende nos primeiros 2 segundos?

## Resultado (13/12/2026): análise técnica do Claude
Arquivo: `docs/testes/teste-video/tati_video_com_voz.mp4` (só veio o vídeo com voz).

| Item | Resultado |
|---|---|
| Formato | 704×1248, 24 fps, 10 s, sem marca d'água · áudio mono 24 kHz |
| Personagem | ✅ cachos, bandana, orelhas, avental, cozinha mantidos · ⚠️ **olhos mudaram de castanho para lilás** · brincos somem e voltam |
| Movimento | ✅ mão no peito, orelhas, celular sem deformar · ⚠️ o vídeo tem **cortes de câmera** sozinho; no último 1 s ela aparece de frente, **sem o celular**, com cara de tédio (descartar) |
| Boca × fala | ✅ boca abre nas falas e fecha nas pausas (sincronia aproximada boa) |
| Fala (transcrição automática) | "Não! Não, não! … Eu mandei o **Pixie praquele**!" → "Pix" e "Kelly" não ficaram claros (conferir de ouvido) · faltou um "não" |
| Ritmo | ⚠️ lento: pausas de ~1,1 a 1,2 s; a frase ocupa 10 s (no corte final, ~5 s) |
| Volume | −15 LUFS, pico 0,0 dBFS (encosta no máximo; a montagem corrige) |
| Limite semanal | 3% → 13% na madrugada inteira (~14 imagens + 1 vídeo); custo de 1 vídeo ainda não isolado |

**Leitura:** o Muse serve para animar com voz, mas como **matéria-prima**: a gente corta o trecho bom, acelera as pausas e trava os detalhes (cor dos olhos) no prompt. O dono precisa ouvir e dizer se a voz agrada.

