# Comandos do Jogador — Playbooks para a IA

**Finalidade:** instruções **passo a passo** que a IA deve seguir ao receber cada comando.  
**Branch canônica:** `feature/linha-estavel`  
**Última atualização:** 26 de Setembro de 2026

> Tabela resumida também em [instrucoes_projeto.md](instrucoes_projeto.md).  
> Tier-0: [logs/context_pack_atual.md](../logs/context_pack_atual.md) · [fatos_duros.md](fatos_duros.md) · [vozes.md](vozes.md). O **Quer agora** de quem está no NOW é a vontade do turno.

---

## Regras gerais (todo comando)

1. **Reconhecer** o comando na primeira linha da resposta.
2. **Não narrar cena de RP** até concluir o playbook — exceto se o jogador pediu explicitamente “e continue” no mesmo turno.
3. **Ler arquivo local** primeiro; se faltar, divergir ou sandbox vazio → **RAW**:  
   `https://raw.githubusercontent.com/Klaillton/Cyberpunk/feature/linha-estavel/<caminho>`
4. Hierarquia: **RAW/repo estável > sandbox local > memória de chat / share**.
5. **Não** commit/push sem confirmação explícita do jogador (salvo o turno já ser “commit e push”).
6. **Não** inventar fatos ausentes dos arquivos (F02).
7. Playbooks são **independentes de região** (Pack / Night City / estrada). Só mudam os **paths** lidos conforme o NOW do context pack / board.

---

## A) `[Refresh contexto]`

**Objetivo:** reancorar o modelo no meio do chat sem recarregar a campanha inteira.

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Refresh contexto — tier-0.` |
| 2 | Abrir **nesta ordem**: `logs/context_pack_atual.md` (incl. bloco **MOTOR** + **NORTE** + **AGENDA** + **META-ROTEIRO**) → `sistema/fatos_duros.md` → `sistema/vozes.md` (referência de boca) → (só se pack vazio/contraditório) `board/board_campanha.md`. |
| 3 | Se local falhar: mesmos paths via **RAW**. |
| 4 | **Proibido** neste comando: reler ficha completa, todos os relacionamentos, todos os `sessao_resumo_*`, pasta `pulso_do_mundo` inteira. `vozes.md` é a leitura de boca deste comando. Quando o turno abre, a vontade é o **Quer agora** de quem está no NOW. Uma coisa. Nota muda (fechado / já usado / a coisa) não sai na resposta. Não reler o chat pelo estilo. |
| 5 | Responder **no formato fixo abaixo** (obrigatório) — **inclui linha Motor**. |
| 6 | Se o jogador **não** pediu continue/ação no mesmo turno: perguntar se retoma a cena. |
| 7 | Se o mesmo turno trouxer **ação de RP** após o refresh: (a) bloco refresh completo (b) narração **já no ramo da cena**. N1b só se a ação for rádio/ops/combate/viagem. **Proibido** ecoar o procedimento do jogador. |

### Formato de resposta obrigatório

```markdown
**Boot refresh OK**
- Data in-game: …
- Região / local / período: …
- NORTE curto: …
- NORTE médio (1 linha): …
- Fato duro 1 (ex. F03 Warden terrestre): …
- Fato duro 2 (ex. F04 Stitch ≠ Doc): …
- Motor: N1 sem eco · resultado-primeiro se OPERAÇÃO · AGENDA #… (1 linha do gancho ativo)
- Meta-roteiro: regra lida. Nó atual: …
- Vozes: `sistema/vozes.md` lido. Ramo da cena: … · Quer agora de quem está no NOW, uma coisa. A nota não sai nesta resposta.
- Conflito detectado? Não | Sim — fonte vencedora: RAW/board/pack
```

### Quando sugerir (proativo)

- Zona informativa de chat (ctrl ≥ 40; Controle de chat em [diretrizes_narrador.md](diretrizes_narrador.md)). O número não sugere Refresh.
- Mudança de local ou região
- Fim de combate / job
- Jogador confuso sobre “onde estamos” ou “o que está pendente”
- Estilo eco dominante (sugerir também `[Motor de cena]` ou **chat novo** com handoff)

---

## B) `[Resumo da Sessão]` / `[Criar resumo da sessão atual]`

**Objetivo:** documentar o chat atual **sem** fechar a sessão nem gravar no git automaticamente.

**Sinônimos:** os dois títulos acima = **mesmo playbook**.

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar o comando. |
| 2 | Ler: `logs/sessao_resumo_template.md` + `sistema/registro_arquivos.md` (próximo número **NNN**). |
| 3 | Extrair do **chat desta sessão** apenas eventos que **ocorreram** (não inventar off-screen; não copiar sessão anterior). |
| 4 | Alinhar cabeçalho (data/local) com `context_pack_atual` / `board`. |
| 5 | Preencher o template: Eventos Principais, Mudanças de Estado, Decisões, Pendências, Observações do Narrador. |
| 6 | Listar **candidatos** a “Arquivos Atualizados Nesta Sessão” (ainda **sem** editar). |
| 7 | **Mostrar o markdown completo** do resumo no chat. |
| 8 | Perguntar o que fazer a seguir: |
| | (a) Só manter no chat |
| | (b) Gravar `logs/sessao_resumo_NNN.md` |
| | (c) Também atualizar estado (board etc.) — preferir então o comando **Finalizar** |
| 9 | **Não** editar board, consequências, handoff ou context pack **neste** comando, a menos que o jogador peça no mesmo turno. |

### Diferença vs Finalizar

| | Resumo (B) | Finalizar (C) |
| - | ---------- | ------------- |
| Gera texto de resumo | Sim | Sim |
| Propaga estado (board, pack, handoff) | Não (salvo pedido extra) | Sim (após confirmação) |
| Encerra sessão operacionalmente | Não | Sim |

---

## C) `[Finalizar sessão e gerar resumo]`

**Objetivo:** fechar a sessão de forma canônica: resumo + **matriz completa de ledgers** + context pack + handoff.

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Finalizar sessão — playbook completo.` |
| 2 | Ler: `sessao_resumo_template.md`, `registro_arquivos.md` (NNN), `board`, `dashboard_contexto`, `event_queue`, `como_atualizar_arquivos.md`, `context_pack_atual`, `fatos_duros`, `logs/notas_sessao.md`, **e a matriz de ledgers:** `consequencias/consequencias_persistentes.md`, `heat.md`, `reputacao.md`, `economia.md`, `logs/downtime_ryan.md`, `logs/projetos_ryan.md`, `facoes/` relevantes, `relacionamentos/faccao_relacionamentos.md`, `pulso_procedimento.md` (se data avançou). Se a cena era momento importante ou job, ler também `sistema/roteiro_pendencias.md` e a nota de saída do job, se houver. |
| 3 | Calcular **data início → fim** da sessão e quantos **dias in-game** passaram. |
| 4 | Gerar **rascunho** de `logs/sessao_resumo_NNN.md` (conteúdo como em B), com seções: Rep/Heat/Econ · **Mecânica/ferimentos** · Downtime · Facções/Consequências · Pulsos (dias) — usar **“sem delta”** quando avaliou e nada mudou. **Ruleset** no cabeçalho (ex. 1.4.0). A linha **Conversa** aponta para `logs/chats/sessao_NNN.md`. Sem histórico, essa linha fica de fora. |
| 5 | Montar **tabela de mudanças propostas** (Arquivo → o que muda). **Sempre avaliar** (não pular por omissão): |
| | - Missão/local/NPCs → `board`, `dashboard` |
| | - Impacto permanente / arco → `consequencias` |
| | - Facção / pack / corp → `facoes/`, `faccao_relacionamentos`, `reputacao` |
| | - Exposição → `heat` |
| | - Dinheiro / materiais / projetos pack → `economia` (macro) |
| | - Item criado/consumido/scav/transferido **ou** capacidade nova de ator → `economia.md` § Atores / § Estoque / § Ryan mínimo |
| | - **IP da sessão (só ativos: hoje Ryan e Valk):** escolher a faixa pela tabela do livro (págs. PDF 411–412) conforme o que foi jogado; propor N + motivo em 1 frase; atualizar o IP da ficha (acerto/gasto/saldo) **só após o sim**. |
| | - **Δ caixa do Ryan:** ganho/gasto de eb → `economia.md` (topo); registrar o saldo após. |
| | - Ryan produziu (oficina, scav, construção) → `logs/downtime_ryan.md` |
| | - Ideia ou spec (não o trabalho feito) → `logs/projetos_ryan.md`. Não reescrever. Status ou fato novo |
| | - NPCs → relacionamentos relevantes |
| | - **1+ dia in-game** → [pulso_procedimento.md](pulso_procedimento.md) (ciclos faltantes ou gap B1 documentado); região atual only |
| | - **Sempre:** `logs/context_pack_atual.md` (incl. **NORTE** + **AGENDA DA CENA** do NOW; se **local/região mudou**, reescrever agenda inteira; **NORTE:** só a linha cujo horizonte mudou; **META-ROTEIRO:** a regra fica; o nó mora neste bloco; frase no chat não é nó; reescrever o nó se o momento resolveu) + `logs/handoff_atual.md` |
| | - **Momento importante ou job:** três linhas no rascunho, antes do sim. (1) Nota: saída jogada, o que ficou fato, o que continua hipótese. Se o momento fechou, a nota seguinte já escrita, com uma direção e uma forma de resolver. O nó aponta para ela. Nota seguinte em branco bloqueia o sim, como uma linha `?`. (2) Pessoa que cumpriu o papel. Já existia: relacionamento, se houve delta. De fora do roster: o jogador diz se é recorrente (ficha mínima + mapa) ou só deste job (tabela do job). Dúvida é `?`. Pessoa nova nasce na nota, pelo checklist de `roteiro_pendencias.md`, não no meio da cena. (3) Lugar em que a cena fechou. Card já existe, ou promove para `set_lugares.md`. Sem card e sem “não promove”, não fecha. Cor não promove. |
| | - **Cada linha** de `logs/notas_sessao.md` entra na tabela com um destino: **promove** (seção sugere o arquivo; dúvida não escolhe), **fica** (continua no rascunho), ou **não promove** (sai, com uma frase no resumo). Destino incerto = `?`. Não chutar. |
| | - `registro_arquivos` se novo resumo ou arquivo |
| | - **Histórico do chat:** `logs/chats/sessao_NNN.md`, via `python scripts/exportar_chat.py --sessao NNN --share <url>` ou `--arquivo <caminho>`. Sem fonte = `?`. Não reconstruir a conversa de memória. “sem histórico” fecha sem o arquivo e sem a linha **Conversa**. O script liga o resumo no cabeçalho do chat e a linha no índice `logs/chats/README.md`. O arquivo não entra no boot |
| 5b | **Gate de consistência (bloqueia o sim):** comparar data/hora in-game, local, sessão vigente e pendências (ex.: debrief) entre `context_pack_atual`, `board`, `dashboard_contexto`, `handoff_atual` e `arco_ativo`. Precedência: **pack > board > dashboard > arco_ativo**. Divergência não explicada **bloqueia o sim**: listar e corrigir antes. **Proibido** registrar "sem delta, salvo X": ou X é delta e entra na tabela, ou é "sem delta". Rodar `python3 scripts/verificar_consistencia.py --estado` e exigir **0 falhas**. |
| 6 | **Mostrar ao jogador:** (1) resumo completo; (2) tabela Arquivo → mudança (incluir linhas “sem delta” se quiser transparência); (3) cada nota com promove / fica / não promove / `?`. |
| 7 | **Parar.** Pedir confirmação explícita: aplicar arquivos? commit/push? Linha `?` precisa de resposta antes do sim (promove para onde, fica, ou não promove). |
| 8 | **Só após confirmação:** escrever arquivos no workspace. |
| 9 | **Ordem de escrita:** `sessao_resumo_NNN` (com a linha **Conversa**, se houver histórico) → `logs/chats/sessao_NNN.md` (só se houve share ou arquivo; o script copia, não resume, e liga os dois lados mais o índice) → board + dashboard → event_queue → consequencias → facoes/ + faccao_rels (se tocado) → relacionamentos NPC/crew → ficha mínima do NPC recorrente, se o jogador promoveu → heat + reputacao + economia → downtime_ryan (se produziu) → projetos_ryan (se a spec mudou; não reescrever) → pulso (se 1+ dia) → **nota de saída** (`sistema/roteiro_pendencias.md` e, se for job, a seção do job) junto com o **nó** → **context_pack** → **handoff** → registro. **Por último, nas notas:** tirar só o que promoveu ou o que foi “não promove”. O que ficou leva `~NNN` e continua no arquivo. No próximo finalizar, linha `~` volta à tabela. Não esconder. O chat não entra no handoff. |
| 10 | Responder com: lista de paths **avaliados e** alterados + próximo NNN+1 + lembrete de handoff se chat novo. |
| 11 | Commit/push **somente** se o jogador confirmou. |

### Checklist rápido (colar na cabeça)

```text
[ ] Dias in-game (início → fim)
[ ] Board + dashboard
[ ] Event queue
[ ] Consequências
[ ] Facções / facção_rels
[ ] Heat / reputação / economia macro (delta ou “sem”)
[ ] Estoque / atores / Ryan mínimo (delta ou “sem”)
[ ] Downtime (Ryan produziu?)
[ ] Projetos (spec mudou? não reescrever `projetos_ryan`)
[ ] Pulso (ciclos ou gap B1)
[ ] Relacionamentos tocados
[ ] Ruleset no cabeçalho do resumo (ex. Ruleset: 1.4.0)
[ ] HP / SW / Death Save (se combate — PC e NPC nomeados)
[ ] SP / ablação (se armadura atingida)
[ ] Loadout / munição (ryan_loadout se gasto relevante)
[ ] HL / chrome (se instalação — 05_cyberware)
[ ] NET run (alarme / Heat / dano Alex — 10_netrunning)
[ ] Eddies delta (economia)
[ ] Testes/combate: 1–3 linhas de outcome mecânico (não só prosa)
[ ] Decisões provisórias mecânicas (promover house rule?)
[ ] Context pack (NOW + NORTE + AGENDA + META-ROTEIRO: regra preservada, nó reescrito se o momento resolveu) + handoff
[ ] Nota de saída: saída jogada, fato vs hipótese, nota seguinte se o momento fechou. Em branco bloqueia o sim
[ ] Pessoa do papel: já escrita, ou recorrente (ficha) vs só deste job. `?` antes do sim
[ ] Lugar da cena: card existe, ou promove para set_lugares. Sem card e sem “não promove”, não fecha. Cor não promove. Pessoa ou lugar novo nasce na nota (`roteiro_pendencias.md`)
[ ] Porta: fechada (só quem a nota pôs) ou aberta (corpos no card). Aberta sem corpos bloqueia a abertura
[ ] Notas: cada linha com promove / fica / não promove; `?` respondido antes do sim; “fica” permanece com ~NNN
[ ] Histórico: share ou caminho, ou “sem histórico”. Não reconstruir. Com arquivo: o resumo aponta o chat; o chat e o índice apontam o resumo. `logs/chats/` não é boot
[ ] Resumo lista paths avaliados
```

**Auditoria pré-camada (somente leitura):** [plans/auditoria_combates_canonicos.md](../plans/auditoria_combates_canonicos.md) — **não** usar para retcon 001–016.

### Caso especial: só RP, estado canônico igual

Ainda gerar resumo mínimo; preencher seções de ledger com **“sem delta”**; atualizar handoff + context pack; board só se data/local in-game avançou (e aí pulso se dia mudou).

### Se passou 1+ dia in-game na sessão

**Obrigatório** (não opcional): seguir [pulso_procedimento.md](pulso_procedimento.md) na **região atual** (não forçar pulso Pack em NC). Se ciclos não foram rodados durante o RP, rodar faltantes no finalize **ou** documentar gap B1.

---

## D) `[Gerar handoff para novo chat]` / `[Preparar novo chat]`

**Objetivo:** regenerar continuidade colável **sem** obrigar novo `sessao_resumo` nem fechar a sessão.

**Sinônimos:** os dois comandos = **mesmo playbook**.

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar o comando. |
| 2 | Ler: `sistema/novo_chat_procedimento.md` + `logs/handoff_template.md`. |
| 3 | Ler estado: `board`, `event_queue`, `context_pack_atual`, `fatos_duros`, último `sessao_resumo_*` se existir. |
| 4 | **Sobrescrever** `logs/handoff_atual.md` (nunca criar série `handoff_011.md`). |
| 5 | Checklist do handoff: |
| | - Metadados (após sessão X / próxima Y) |
| | - Links RAW (context pack, board, handoff, última sessão, comandos) |
| | - NOW (região, local, segredos) + **NORTE** (apontar ao pack; não copiar a tabela) |
| | - O que aconteceu (5–12 bullets) |
| | - Pendências desta sessão (pack); E0XX = `event_queue`, não dump |
| | - Projetos / NPCs quentes **da cena atual** |
| | - **AGENDA DA CENA** no pack (máx. 3 ganchos do local atual; reescrever se local mudou) |
| | - Regras duras (F03, F04, F11, …) + Motor de cena N1–N9 |
| | - **Prompt de abertura colável** (tier-0 primeiro: context pack; 1 linha: não ecoar / delta / agenda) |
| 6 | Se o NOW mudou: atualizar também `logs/context_pack_atual.md` (NOW + **NORTE** se o horizonte mudou + **AGENDA reescrita** se local/região mudou). |
| 7 | Mostrar no chat: confirmação dos arquivos + **Prompt de abertura** para copiar. |
| 8 | Commit/push só com confirmação do jogador. |

### Relação com Finalizar

- **Finalizar (C)** já deve gerar/atualizar handoff + pack no passo 8.
- **Handoff (D)** sozinho serve quando o jogador quer chat novo **sem** fechar com resumo numerado, ou quer regenerar o prompt.

---

## E) Comandos auxiliares

### E1) `[Carregar cena: <tag>]`

Exemplos de tag: `valk`, `pack`, `mule`, `nc`, `kaz`, `stitch`, `job001`, `e015`.  
Tag de lugar abre só o § de [set_lugares.md](set_lugares.md). A tabela `Onde achar` está no topo. `deposito_ryan` não abre. A safehouse não abre.  
Tag de pendência (`e015`, `reyes`, `e008`) abre só o § de [roteiro_pendencias.md](roteiro_pendencias.md). Não é boot.

| # | Ação |
| - | ---- |
| 1 | Declarar tag. |
| 2 | Resolver paths via `registro_arquivos.md` e/ou `mapa_relacional_geral.md` (máx. **1–3 arquivos**). |
| 3 | Ler só esses arquivos (local ou RAW). |
| 4 | Resumir em bullets o que carregou (sem dump completo). |
| 5 | Continuar narração **somente** se o jogador pediu. |

**Não** usar este comando para recarregar a campanha inteira (usar Refresh).

### E2) `[Verificar fato: <afirmação>]`

| # | Ação |
| - | ---- |
| 1 | Identificar o arquivo SoT (fatos_duros, board, ficha, log…). |
| 2 | Abrir local ou RAW. |
| 3 | Citar trecho relevante (curto). |
| 4 | Julgar: **Verdadeiro** / **Falso** / **Parcial** / **Não registrado**. |
| 5 | Se não registrado: dizer que **não existe** no SoT — não inventar. |

### E3) `[Vestindo]` / `[Roupa <modo>]` / `[Roupa <quem> <modo>]`

**Objetivo:** roupa consistente sem abrir o catálogo de ~194 looks.

| Comando | Efeito |
| ------- | ------ |
| `[Vestindo]` | Listar tabela **vestindo agora** (só quem está em cena) |
| `[Roupa street]` / `[Roupa job]` / `[Roupa casa]` / `[Roupa íntimo]` / `[Roupa medical]` / `[Roupa gala]` / `[Roupa formal]` | Pick do **card** do modo para quem está em cena |
| `[Roupa Valk job]` | Pick só para essa personagem |
| `[Roupa arquivo:street_allblack_set.png]` | Fixar look explícito |

| # | Ação |
| - | ---- |
| 1 | Ler [crew_vestindo_agora.md](../fichas/notas_narrador/crew_vestindo_agora.md) + card em [roupa_por_ocasiao.md](../fichas/notas_narrador/roupa_por_ocasiao.md). |
| 2 | Aplicar anti-ontem / últimos 3; pesos **dona** (alto) / pool (médio) / **empréstimo** dona≠ela (baixo); vibe Combina com. |
| 3 | Evitar duas com o **mesmo** arquivo na cena (re-sorteio). |
| 4 | Atualizar estado (origem `dona` ou `empréstimo (Nome)`). |
| 5 | Descrever **1–3 linhas** de roupa e seguir a cena — **não** dump do catálogo. |

**Dona ≠ exclusividade:** outra da casa pode emprestar (polycule/crew).  
**Biblioteca completa** só se o jogador pedir detalhe ou o pick falhar: [crew_guarda_roupas.md](../fichas/crew_guarda_roupas.md).

### E4) `[Vazamento N]` / `[Echo fantasma]` / `[Echo headline]`

**Objetivo:** fixar o nível de exposição da Echo e propagar Heat/Rep.

| Comando | Efeito |
| ------- | ------ |
| `[Echo fantasma]` / `[Vazamento 1]` | Nível 1: Void List + funções; Heat ind. baixo |
| `[Vazamento 2]` | Headline sem rosto |
| `[Echo headline]` / `[Vazamento 3]` | Rosto/handle — **tensão**; ind. alto se for |
| `[Vazamento 0]` | Nada público / engaveta |
| `[Vazamento 4]` | Dossiê / Null / Pack — **crise** |

SoT: [echo_exposicao.md](echo_exposicao.md). Atualizar `heat.md` + `reputacao.md` com 1 linha de delta (ou “sem delta”).

---

## H) `[Agência NPC]` / observação passiva / delegação

**Objetivo:** NPCs falam entre si, decidem micro-ações ou **executam tarefa delegada** sem controlar Ryan e sem repetir o mesmo menu de opções.

**Sinônimos:** `[Agência NPC]` · `*observo em silêncio*` · `espero` · `deixem eles decidirem` · `Valk, planeja…` · `Elias resolve com o Tio Gringo`

**Guia:** [npc_agencia_cena.md](npc_agencia_cena.md)

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar o gatilho (ambiental / passivo / explícito / **delegação**). |
| 2 | Ler NOW em `context_pack_atual.md` → NPCs presentes. |
| 3 | Abrir ficha + pulso de cada NPC na cena (ex.: Valk → `fichas/nomad - lena_valk_kane.md` + `pulso_do_mundo/crew/valk.md`). |
| 4 | Se **delegação** (Ryan pediu plano/logística): NPC entrega **plano concreto** (horário, rota, equipamento, quem fica onde) — **não** pedir de volta "como você quer planejar". |
| 5 | Se **passivo/ambiental**: 1–2 falas NPC↔NPC ou 1 micro-decisão; narrar só o que Ryan percebe. |
| 6 | **Anti-loop:** se a mesma pergunta/opções já apareceu 2× nesta sessão → na 3ª, avançar só com tarefa delegada ou reação escrita no nó. Sem isso, não nasce decisão. |
| 7 | Parar com gancho para Ryan (veto, ajuste, reação) — sem "o que você faz?" genérico. |

### Exemplo rápido (delegação — caça às aves)

- **Jogador:** "Valk, planeja a caça às aves amanhã."
- **Errado:** repetir "qual rota prefere A/B/C?" quatro vezes.
- **Certo:** Valk devolve plano (saída 05h20, rota pelo leste, Scout/Rusty no perímetro, volta 10h30); Ryan só ajusta se quiser.

---

## I) `[Avançar cena]` / `[Pressão]`

**Objetivo:** forçar **1 beat** de plot a partir da AGENDA / NOW quando a cena entrou em mood/eco sem avanço.  
**Escopo:** qualquer local (não amarrado a Pack).  
**Sinônimos:** `[Avançar cena]` · `[Pressão]` · `[Injeta pressão]`

**Guia:** [diretrizes_narrador.md](diretrizes_narrador.md) §7.1 (N1–N8)

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Avançar cena — 1 gancho da AGENDA/NOW.` |
| 2 | Ler: `logs/context_pack_atual.md` → **AGENDA DA CENA** + **NORTE curto** + NOW + pendências quentes. Se agenda vazia: NORTE curto, senão `event_queue.md` filtrado pelo **local/região atual**. |
| 3 | Escolher **1** gancho de maior prioridade **plausível no local atual**. |
| 4 | Narrar o interrupt/avanço em diegese: **sem** eco do último turno do jogador (N1); com **delta** (N2+). |
| 5 | Deixar o jogador reagir. **Não** editar arquivos neste comando (salvo o jogador pedir no mesmo turno). |

### O que não fazer

- Inventar NPC/facção/plot fora do SoT.  
- Usar gancho de **outro local** sem canal in-fiction.  
- Transformar o comando em resumo meta longo — é um **beat narrativo**.

---

## J) `[Motor de cena]` / `[Anti-eco]`

**Objetivo:** reancorar o estilo narrativo **sem** fechar sessão — corrige eco/espelho mid-chat.  
**Sinônimos:** `[Motor de cena]` · `[Anti-eco]` · `[Motor de cena — reler]`

**Guia:** [motor_cena_1pager.md](motor_cena_1pager.md) · [diretrizes_narrador.md](diretrizes_narrador.md) §7.1

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Motor de cena — reancorado.` |
| 2 | Ler: `sistema/motor_cena_1pager.md` + bloco **MOTOR** + **AGENDA** em `logs/context_pack_atual.md` (RAW se preciso). |
| 3 | Responder em **formato curto** (abaixo). **Não** narrar cena ainda, salvo o jogador ter pedido “e continue” / enviado ação no mesmo turno. |
| 4 | Se houver ação no mesmo turno: narrar **já no ramo da cena**. N1b (resultado primeiro) e N8 **só** no ramo rádio/ops/combate; N9 se for viagem limpa; **N13** em todo ramo (situar — sem gavetas na tela). |
| 5 | Mesmo se a ação for um **script longo de SOP** (ex. gerado em chat meta): **não ecoar** — outcomes no ramo 1. Script de tenda ou Pack social não vira SOP. |
| 6 | Se o thread estiver muito contaminado por eco: **sugerir** chat novo com `logs/handoff_atual.md`. A contagem é zona informativa (Controle de chat); o número sozinho não sugere. |
| 7 | Se o jogador colar `[Voz: ramo antes da frase. Ryan pode cortar. NPC não copia o corte.]` ou a trava antiga `[Voz: Ryan pode cortar. NPC não copia o corte. Pack = conversa.]`: aplicar **já** neste turno (ramo da cena). Não discutir personagem. |

### Formato de resposta obrigatório

```markdown
**Motor reancorado**
- N1: a ação dele cabe no gesto, numa linha, e não entra na boca · repetir o que ele fez ou disse, mesmo com outras palavras, não conta · N1b **só** ramo 1 · N2+ ramos 2 e 3 = SHOW + fala do ramo · N8 SOP no ramo 1 · N9 fecho de viagem limpa · **N13 situar** (checklist interno ≠ gavetas na tela)
- Ramo antes da frase: rádio/ops · Pack social · a sós. Ficha muda o vocabulário, não o ramo. Anti-máquina = vocabulário de regra, não personalidade
- AGENDA ativa: #… — …
- Próximo turno: ramo 1 → outcomes primeiro; ramo 2 → conversa, responde ao sentido; ramo 3 → um assunto. Repetir o que ele disse, mesmo com outras palavras, não conta. Sem carimbo. Sem alternativa para devolver o turno.
- Rodapé OOC: `ctrl N/90` continua (não narrar)
- (Opcional) Chat longo com eco pesado → preferir novo chat + handoff
```

---

## Tabela rápida

| Comando | Edita arquivos? | Precisa confirmação para gravar? |
| ------- | --------------- | -------------------------------- |
| `[Refresh contexto]` | Não | — |
| `[Vestindo]` / `[Roupa …]` | Sim (estado vestindo) se fixar look | Não para listar; sim se o fluxo da mesa gravar pack |
| `[Resumo da Sessão]` / `[Criar resumo…]` | Só se jogador pedir (b) | Sim para gravar |
| `[Finalizar sessão e gerar resumo]` | Sim (após sim) | **Sim** antes de gravar |
| `[Gerar handoff…]` / `[Preparar novo chat]` | Sim (handoff ± pack) | Sim para commit/push; gravar local pode ser imediato se o jogador pediu o handoff |
| `[Carregar cena]` | Não | — |
| `[Verificar fato]` | Não | — |
| `[Agência NPC]` / delegação / `*observo*` | Não | — |
| `[Avançar cena]` / `[Pressão]` | Não | — |
| `[Motor de cena]` / `[Anti-eco]` | Não | — |
| `[Ambientar]` / `[O que eu vejo?]` | Não | — |
| `[Imagem do lugar]` | Não | — (opcional; ver política) |
| `[Estoque]` / `[Recursos]` / `[O que tem: …]` | Não | — |
| `[Anotar]` / `[Anotar: …]` | Sim, só `logs/notas_sessao.md` | Específico grava a frase. Genérico mostra e espera o `grava`. Não distribui. |

Letras F e G: reservadas (sem uso).

---

## J2) `[Ambientar]` / `[O que eu vejo?]`

**Objetivo:** forçar **bloco AMBIENTE** (layout jogável + opções) sem fechar sessão.  
**Sinônimos:** `[Ambientar]` · `[O que eu vejo?]` · `[Descreve o lugar]`

**Guia:** [cena_ambientacao_ganchos.md](cena_ambientacao_ganchos.md)

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Ambientar — bloco de local.` |
| 2 | Ler NOW em `context_pack_atual` (local/região) + guia de ambientação. |
| 3 | Entregar **só** o bloco AMBIENTE: os itens do §2.1 (sentidos, layout, cobertura, recursos, pessoas, **3–5 opções**) **numa situação** (N13) — não imprimir os rótulos. |
| 4 | Fechar com **1 gancho** com conteúdo (não “o que você faz?” vazio). |
| 5 | Se o jogador já mandou ação no mesmo turno: ambientar **e** resolver a ação (terreno primeiro se a ação depender dele). |

---

## J3) `[Imagem do lugar]` (opcional)

**Objetivo:** 1 visual de **estabelecimento** do local atual — **não** substitui texto.  
**Política:** [cena_ambientacao_ganchos.md](cena_ambientacao_ganchos.md) §6.

| # | Ação |
| - | ---- |
| 1 | Só se local novo, landmark, ou pedido explícito — **não** todo turno. |
| 2 | Primeiro garantir que o bloco AMBIENTE textual existe (gerar se faltar). |
| 3 | Se a plataforma permitir gerar imagem: 1 establishing shot alinhado ao bloco (RED/2045, sem UI de jogo). |
| 4 | Se não puder gerar: descrever o bloco com mais 2–3 detalhes visuais **ou** recusar busca web como “foto canônica” (ref. de mood genérico no máx.). |
| 5 | Opções de jogo continuam no **texto**, não na imagem. |

---

## K) `[Estoque]` / `[Recursos]` / `[O que tem: <filtro>]`

**Objetivo:** consulta **sob demanda** ao ledger de micro-recursos — **sem** inventário RPG no tier-0.  
**Sinônimos:** `[Estoque]` · `[Recursos]` · `[O que tem: X]` · `[Estoque: Ryan]` · `[Estoque: destilaria]`

**SoT:** [economia.md](../economia.md) — § Atores · § Estoque · § Ryan mínimo

### Passos

| # | Ação |
| - | ---- |
| 1 | Declarar: `Estoque — consulta ledger.` |
| 2 | Abrir `economia.md` (local ou RAW). |
| 3 | **Filtrar:** (a) argumento do jogador (ator, item, local) **ou** (b) default = **região/local do NOW** + **Ryan mínimo** + atores presentes na cena. |
| 4 | Responder **só linhas relevantes** (alvo ≤ ~15 linhas): IDs, item, onde, qtd, nota curta. Incluir **capacidade** do ator se o filtro for facility/NPC. |
| 5 | Se nada bater: **“Não registrado no SoT”** — **não inventar** estoque “óbvio”. |
| 6 | **Não** narrar RP salvo o jogador pediu continue no mesmo turno. |
| 7 | **Não** dump da tabela inteira (mata legibilidade; não é o objetivo). |

### Exemplos

```text
[Estoque]                 → NOW + Ryan mínimo
[Estoque: Ryan]
[Estoque: destilaria]     → A-ELI + P* ligados
[O que tem: sabonete]
[Recursos: Pack]
```

---

## L) `[Anotar]` / `[Anotar: …]`

**Objetivo:** segurar um fato fresco num rascunho só, antes que o chat perca a planta.  
**Arquivo:** [logs/notas_sessao.md](../logs/notas_sessao.md). **Não é cânone.** Não entra no boot.  
**Não distribui** para set, economia, downtime, board, pack, handoff ou relacionamento. Isso é o `[Finalizar]`.  
**Sinônimos:** `[Anotar]` · `[Anotar: <fato>]` · `[Anotar: do <marco> até agora]`

`ctrl N/90` não é índice. O trecho tem de estar neste chat. Se o jogador citar um intervalo que o fio já não tem, dizer isso e parar. Não inventar o que estava no chat anterior.

### Específico — `[Anotar: <fato>]`

| # | Ação |
| - | ---- |
| 1 | Declarar: `Anotar — específico.` |
| 2 | A frase do jogador é a nota. Não trocar por um rótulo (“melhoraram o banho”). |
| 3 | Uma linha sob a seção: **Lugar** (planta, circuito, máquina) · **Downtime** (o que Ryan produziu) · **Estoque** (item, qty, onde) · **Relação** (promessa, acordo) · **Mecânica** (HP, munição, gear) · **Pendência** (ponto fechado de plano, ainda sem obra) · **Saída** (como a cena ou o job fechou, ou a nota seguinte) · **NPC de job** (nome, papel, recorrente ou só deste job). Se ambíguo, **Pendência**. |
| 4 | Gravar em `logs/notas_sessao.md`. Criar o arquivo a partir do molde se faltar. |
| 5 | Fora da cena, mostrar seção + linha gravada. |
| 6 | Não narrar, salvo o mesmo turno ter pedido continue ou trazido ação. |
| 7 | Não commit, salvo o turno pedir `commit a nota`. |

### Genérico — `[Anotar]` ou `[Anotar: do <marco> até agora]`

| # | Ação |
| - | ---- |
| 1 | Declarar: `Anotar — rascunho, ainda não gravei.` |
| 2 | Ler só o trecho que ainda está neste chat, do marco citado até a mensagem atual. Sem marco: o beat importante imediatamente anterior. |
| 3 | Mostrar **lista de fatos**, um por linha, com a seção sugerida. Plano longo = pontos fechados, não a conversa. Peça, nome, medida e circuito ficam escritos. |
| 4 | **Não** escrever o arquivo neste turno. |
| 5 | Parar. Esperar correção, `grava`, ou `commit a nota`. |

No turno seguinte:

| Pedido | Ação |
| ------ | ---- |
| Correção | A lista corrigida substitui o rascunho. Mostrar de novo. Ainda não gravar, salvo o turno também dizer `grava`. |
| `grava` | Escrever as linhas aprovadas. Mostrar seção + linha. Não distribuir. Não narrar. |
| `commit a nota` | Só com a nota já gravada. Commit **apenas** de `logs/notas_sessao.md`. Push só se o turno pediu. Não distribuir. |

### No finalizar

A seção **sugere** o destino. Não força. Dúvida vira `?` na tabela, e o sim espera a resposta. Três saídas, ditas pelo jogador:

| Saída | O que acontece |
| ----- | -------------- |
| **promove** | A linha vai para o arquivo do destino e sai do rascunho. |
| **fica** | Continua em `notas_sessao.md`, marcada `~NNN`. No próximo finalizar volta à tabela. Não é cânone enquanto fica. |
| **não promove** | Sai do rascunho e ganha uma frase no resumo. Sem essa frase, não sai. |

Finalizar abortado: nada sai. O arquivo não esvazia por completo se sobrou “fica”.

| Seção | Destino sugerido |
| ----- | ------- |
| Lugar | `sistema/set_lugares.md` (cartão existente ou linha nova) |
| Downtime | Trabalho feito → `logs/downtime_ryan.md`. Ideia ou spec → `logs/projetos_ryan.md` |
| Estoque | `economia.md` § Atores / Estoque / Ryan mínimo |
| Relação | relacionamento do NPC tocado |
| Mecânica | loadout, ficha ou o bloco de mecânica do resumo |
| Pendência | `event_queue.md`, ou uma linha de pendência no resumo se ainda não for evento |
| Saída | `sistema/roteiro_pendencias.md` e o nó do pack. Se o momento fechou, a nota seguinte entra no mesmo sim |
| NPC de job | ficha mínima em `fichas/npc/` + mapa, se recorrente. Só a tabela do job, se não volta |

---

## Referências

- [Context pack](../logs/context_pack_atual.md) · [Fatos duros](fatos_duros.md) · [Instruções](instrucoes_projeto.md) · [Economia / estoque](../economia.md)
- [Diretrizes IA](diretrizes_ia.md) · [Diretrizes Narrador](diretrizes_narrador.md) §7.1 · [Motor 1pager](motor_cena_1pager.md) · [Agência NPC](npc_agencia_cena.md)
- [Como atualizar](como_atualizar_arquivos.md) · [Novo chat](novo_chat_procedimento.md)
- [Template resumo](../logs/sessao_resumo_template.md) · [Template handoff](../logs/handoff_template.md)
