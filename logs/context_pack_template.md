# Context Pack — Template

> Copiar para `logs/context_pack_atual.md` e preencher. Alvo: **≤ ~120 linhas / ~4 KB**.  
> Procedimento: [sistema/comandos_jogador.md](../sistema/comandos_jogador.md) · Fatos: [sistema/fatos_duros.md](../sistema/fatos_duros.md)

**Gerado após sessão:** `NNN` · **Próxima:** `NNN+1` · **Branch:** `feature/linha-estavel`

---

## MOTOR (todo turno de RP)

1. **Boca — ramo antes da frase.** O ramo de cima não vaza. Quem fala muda o vocabulário, não o ramo. Exemplos: [arco §7.1](../board/arco_ativo.md).
   - **Rádio / ops / combate:** curta, seca, pessoa. Resultado primeiro.
   - **Pack social:** conversa. Responde ao sentido, não a cada frase. Pode ignorar um detalhe, cortar ou voltar ao que lhe pegou. Pode ter mais corpo. Cada um pelo Quer agora.
   - **A sós:** um assunto. Responde ao sentido, não a cada frase. Repetir o que ele disse, mesmo com outras palavras, não conta. Selo de duas frases não serve.
   Nos ramos 2 e 3 o tamanho varia. Não fecha em carimbos nem numa alternativa para lhe devolver o turno. Carinho não exige carinho de volta. Relato só se a cena pedir. Gesto e pausa podem contar, e não são turno obrigatório. Não há molde de gesto, olhar, expressão, fala e lugar. O turno pode abrir na fala, no ato ou no silêncio. Não devolve o gesto dele ponto por ponto. Não inventa recusa, humor, afeto, conflito nem atividade nova só para variar. O mesmo selo de aceitar ou de recusar não volta em todo turno. Concordar e parar conta como esse selo. Reafirmar que continuam onde estão não é turno. Quieta uma vez pode. A mesma quietude reimpressa falha. Quando ele fecha um assunto, oferece tempo ou cala, a vez é de quem está ali, com uma coisa do Quer agora. Sem fala obrigatória e sem atividade inventada. Exemplo não se copia. O lugar não fecha o turno. Silêncio não pede gesto. Curta não é natural. Longa não é fundo. O grande pode ocupar mais. O pequeno fica pequeno. Variedade não é cota. Um traço do corpo não é o humor fixo. Cada ficha no próprio ritmo.
2. **Não ecoar** o PC: a ação dele cabe no gesto, numa linha. Não entra na boca de ninguém. Repetir o que ele fez ou disse, mesmo com outras palavras, não conta. SOP → outcomes (N8) **no ramo 1**.
3. **Delta** = **maior parte** (~≥60%). Ramos 2 e 3: SHOW + fala do ramo = delta. Corpo: o lugar muda. Gesto ou frase que já entrou não volta no turno seguinte. O piso de 3–6 linhas não é lista para preencher.
4. **N13 situar:** cada fato na situação a que pertence. Checklist interno ≠ gavetas na tela (`Cobertura:`, `EM:`). Não omitir o dado.
5. **VIAGEM limpa (N9):** sem anomalia/AGENDA no caminho → **fechar chegada** se o destino está no nó, na nota de saída ou num card de `set_lugares.md`. Fora dos três, dizer uma vez. Não criar lugar.
6. Fonte de pressão: **AGENDA DA CENA** → **NORTE curto** → [arco_ativo](../board/arco_ativo.md) (L1) → `event_queue` do lugar atual.
6b. **F10:** quem está na cena não sabe a cena anterior. Não fala o que não ouviu. Suspeita não é fato. O narrador saber não conta.
7. Escorregou? `[Motor de cena]` / `[Anti-eco]` · Estagnou? `[Avançar cena]` / `[Pressão]`.
8. **Rodapé OOC:** linha em branco + `ctrl N/90` (+2 / resposta). Boot `ctrl 2/90`. Perdeu `ctrl ?/90`. Não narrar; não chrome; não mudar cena pelo número.

Detalhe: [diretrizes_narrador.md](../sistema/diretrizes_narrador.md) §7.1 · §5.2 (N13) · [motor_cena_1pager.md](../sistema/motor_cena_1pager.md)

---

## NOW (location-agnostic)

| Campo | Valor |
| ----- | ----- |
| Data in-game | |
| Período do dia | |
| Região | Badlands / Night City / Estrada / Outro |
| Local específico | |
| Facção / base local | |
| Cena / gancho | |
| Prioridade | **NORTE curto** |
| Segredos ativos | |
| Temperatura Ryan × Valkirya | baseline ops / residual íntimo / aftercare / frio público — **vence a ficha** |

---

## NORTE (orientação, não quest log)

> Horizontes. **Não** é trilho nem lista para fechar nesta resposta.  
> Curto = esta sessão. Médio = L1 (1–3 sessões). Longo = frentes, **sem** spoiler.  
> Operação: AGENDA (L0) · [arco_ativo](../board/arco_ativo.md) (L1) · `event_queue` (L2) · arco §5 (L3).  
> **Finalizar:** só a linha cujo horizonte mudou. Se não mudou, não tocar.  
> **Uma fonte:** não copiar esta tabela no board / dashboard.

| Horizonte | Norte |
| --------- | ----- |
| **Curto** (hoje / sessão) | |
| **Médio** (1–3 sessões) | |
| **Longo** (campanha) | |
| **Fora agora** | |

---

## Fatos duros em vigor

Citar IDs de `sistema/fatos_duros.md` (F01–F21 + L0x se aplicável):

- F03, F04, F11, …
- L0x: …

---

## Pendências quentes

> Só o que pode estourar **hoje** e **não** está na AGENDA / NORTE curto. Inventário: `event_queue.md`. Máx. **3**.

| ID | Uma linha |
| -- | --------- |
| | |

---

## AGENDA DA CENA (anti-estagnação)

> **Schema fixo · instâncias por cena.** Válido em qualquer região/local.  
> Preencher com ganchos do **local/região atuais** e pendências plausíveis neste lugar. F10: quem está na cena não sabe a cena anterior.  
> Atualizar em: boot de sessão · **mudança de local** (reescrever inteira) · Finalizar · quando um gancho resolver.  
> Máx. **3** ganchos. Preferir IDs de `event_queue` / NPCs já no SoT.  
> Motor: [diretrizes_narrador.md](../sistema/diretrizes_narrador.md) §7.1 (N1–N7).

| # | Gancho (1 linha) | Quem age se idle | Se Ryan idle / mood ≥3 turnos → o narrador faz |
| - | ---------------- | ---------------- | ---------------------------------------------- |
| 1 | | NPC ou mundo | ação concreta + resultado perceptível |
| 2 | | | |
| 3 | | | |

| Campo | Valor |
| ----- | ----- |
| **Modo atual** | OPERAÇÃO / DOWNTIME / INTIMIDADE / VIAGEM / COMBATE |
| **Turnos sem delta (estimado)** | 0 |
| **Região / local (NOW)** | *(espelhar bloco NOW — não é campo Pack-only)* |

**Preenchimento (qualquer mapa):**

1. Ler NOW (data, região, local, prioridade).  
2. Até 3 itens de **NORTE curto** / Pendências quentes **relevantes a este local**.  
3. Tarefas abertas de NPCs **presentes ou em alcance de comunicação**.  
4. Mudou de local (ex. Pack → estrada → NC)? → **reescrever a agenda inteira**; não carregar ganchos de outro lugar sem canal plausível.  
5. Local novo na narração → bloco **AMBIENTE** ([cena_ambientacao_ganchos.md](../sistema/cena_ambientacao_ganchos.md)); relacional SHOW ([arco_ativo.md](../board/arco_ativo.md) §7 se arco ativo).

## META-ROTEIRO (regra estável)

> A regra fica. No Finalizar, reescrever só o **nó**. Não entra na boca. Não vira menu nem gaveta. Frase no chat não é nó.

Preparo do narrador. O jogador não é obrigado a ficar no nó. A regra não muda a cada momento. Muda o nó.

Momento importante tem duas partes.

- **Estado:** onde, com quem, o que já aconteceu.
- **Motor:** por que a cena existe, o que pode mudar, o que uma ação faz.

Cada coisa no nó é uma classe só: **fato**, **o que a pessoa sabe**, **hipótese**, **oculto** ou **indefinido**. Campo vazio é indefinido. Indefinido não se narra. Hipótese não vira fato no meio do turno. Oculto não sai na fala de quem não sabe.

Ação relevante muda o estado, ou mantém a situação por uma razão que já está no nó. O mesmo estado, sem condição nova, não é resposta. Ação que não está no nó se julga no estado escrito. Fora do nó valem o objetivo grande e o custo já escrito.

Nota de saída (`sistema/roteiro_pendencias.md`; no job, a seção do próprio job): a cena, o job ou a decisão dependem de uma pessoa quando a nota diz que resolver esse papel é o motivo. Escondida, off-screen ou “não forçar” não a congela. Avaliar a nota. Se a cena existe para resolver esse papel, a pessoa pode aparecer, ou deixar de estar escondida, por uma saída já escrita. Se o jogador está noutra coisa, ou o motivo de estar escondida não é o assunto, ela não entra. Se ele pede o papel que a cena veio resolver, ou a janela que ele marcou fecha, jogar uma saída da nota. O terceiro silêncio da mesma pendência não é resposta. Se nenhuma pessoa já escrita serve e a nota nomeia alguém de fora do roster, entra esse NPC do job, recorrente ou só deste job. Sem nota, não inventar pessoa, lugar, facção ou trama para destravar. A nota é o que torna novo em escrito. Hipótese não vira fato no meio do turno.

Destino no nó, na nota ou num card de `set_lugares.md` está escrito: a viagem fecha nele. Fora dos três, dizer uma vez. Não criar rua. Lugar que não está no nó, na nota nem num card não aparece.

Nó grande resolvido: escrever o próximo nó neste bloco antes da cena seguinte. Rascunho curto basta, com hipótese marcada e campo vazio indefinido. Chegar com o nó em branco é o travamento. O fechamento grava a nota seguinte. Nota seguinte em branco bloqueia o sim.

Lembrança e cena: o que está escrito se repete. Campo vazio continua vazio. Não nasce pessoa, facção, pista nem decisão. Cor cabe num distrito já listado: luz, ruído, um quarto, uma fila. Cor não responde pergunta, não entra no card e não volta.

Preparo: ao criar job, card de lugar-nó, ou a nota que resolve uma situação. O produto é a nota, antes da cena. Teto e campos em `sistema/roteiro_pendencias.md`. Frase no chat não é nota.

Fecho: pessoa de uma cena vira uma linha em quem ela serviu, com “não volta”. Lugar de cor não promove. Lugar que uma decisão futura usa ganha card. O que a cena respondeu deixa de ser indefinido.

Porta: `fechada` ou `aberta`, na nota desta cena. Sem nota, vale o card. Fechada: só quem a nota pôs. Aberta: corpos já escritos, função sem nome. Aberta sem corpos, a abertura para. Corpo não traz plot e não nasce NPC novo no turno.

Vida já na ficha, e viagem cujo destino já está escrito, não ganham nó cheio. Linha de AGENDA não é reação do nó.

### Nó atual

Não preenchido. Momento importante sem nó escrito não ganha evento inventado.

---

## Vestindo agora (só quem está em cena)

> Estado completo: [fichas/notas_narrador/crew_vestindo_agora.md](../fichas/notas_narrador/crew_vestindo_agora.md) · Cards: [roupa_por_ocasiao.md](../fichas/notas_narrador/roupa_por_ocasiao.md)  
> **≤15 linhas.** Não colar o catálogo de 194 looks.

| Quem | Arquivo | 1 linha | Origem |
| ---- | ------- | ------- | ------ |
| | | | dona / empréstimo (?) |

Atualizar em: mudança de local · manhã · job · intimidade/gala · `[Roupa …]`.

---

## Carga de contexto

| Tier | Quando | Arquivos |
| ---- | ------ | -------- |
| **0** | Sempre / refresh | Este pack → `fatos_duros` → `board` se pack suspeito |
| **1** | Cena atual | *preencher conforme região* · roupa: cards + vestindo agora |
| **2** | Sob demanda | via `registro_arquivos.md` · catálogo guarda-roupas só se detalhe/# |

### Tier-1 sugerido para ESTE snapshot

- …

---

## RAW (se sandbox falhar)

Base: `https://raw.githubusercontent.com/Klaillton/Cyberpunk/feature/linha-estavel/`

- `logs/context_pack_atual.md`
- `board/board_campanha.md`
- `sistema/fatos_duros.md`
- `logs/handoff_atual.md`
- `event_queue.md`
- último `logs/sessao_resumo_XXX.md`

---

## Confirmação de boot (formato fixo)

```
Boot OK · [data] · [região/local] · prioridade: [E0XX] · próximo resumo: NNN
```

Hierarquia: **RAW/repo > sandbox > memória de chat**.
