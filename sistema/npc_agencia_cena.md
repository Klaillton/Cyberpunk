# Agência de NPCs in-scene

**Finalidade:** Playbook para NPCs **falarem entre si**, **decidirem micro-ações** e **executarem tarefas delegadas** enquanto Ryan está na cena — sem controlar o protagonista e sem devolver o mesmo menu de opções ao jogador.

**Complementa:** [pulso_procedimento.md](pulso_procedimento.md) (off-screen, 1×/dia) · [diretrizes_narrador.md](diretrizes_narrador.md) §3 e §7.1 (Motor de cena)

**Branch:** `feature/linha-estavel` · **Atualizado:** 29 de Julho de 2026

**Escopo:** qualquer local (Pack, Night City, estrada, base, job). Regras fixas; quem age e o que cobram vêm do NOW / AGENDA.

---

## 1. Princípios (hard rules)

| Regra | Detalhe |
| ----- | ------- |
| Ryan não é controlado | Narrador não escreve ações, falas nem decisões do protagonista. |
| F10 conhecimento | Quem está na cena não sabe a cena anterior. Não fala nem reage ao que não presenciou e de que ninguém o informou. O narrador saber não conta. Suspeita sai como suspeita, não como fato. |
| Sem inventar | Nomes e facções vêm de board, fichas, pulsos — não criar personagens genéricos (ex.: "Gus", "Marcus"). |
| Escala | Autonomia = **micro** (planejar caça, pedir peça, discordar, organizar rota). Missão de facção / segredos (F11, L03, etc.) → PC ou autoridade local quando couber. |
| **Delegação executa** | Se Ryan **delegou** uma tarefa ("Valk, planeje X"), o NPC **entrega o plano** — não devolve o trabalho disfarçado de pergunta. |
| **Anti-loop** | Se a mesma pergunta/opções A/B/C já apareceu **2×** na sessão, na 3ª o narrador avança só com tarefa delegada ou reação escrita no nó. Sem isso, o estado muda por condição já escrita, ou se mantém pela razão já escrita. Não nasce decisão nova. |
| **Anti-plateia** | Após **2 turnos** só observando sem ação, o NPC **age** com tarefa ou reação já escrita. Sem isso, não nasce decisão. |
| **Vida quando o turno abre** | Ramo 2 e 3: quando ele fecha um assunto, oferece tempo ou cala, o NPC presente traz uma coisa sua já escrita na ficha ou no cartão de vozes. Uma. Sem molde. Sem atividade inventada. Sem fala obrigatória. Os 2 turnos acima são para ops, não para esperar ter vontade. |
| **Agenda não congela (N5)** | Em ops, tarefa aberta na AGENDA + PC passivo ≥2 turnos → NPC **executa** e o PC só percebe o resultado. No ramo 2 e 3 a agenda de plot fica calada; a vida quando o turno abre não espera esses 2 turnos. |
| **Cena solo** | Sem NPC presente: pressão = AGENDA (mundo, drones, tempo, rádio se canal plausível) — não “inventa plateia”. |

---

## 2. Gatilhos

| Modo | Quando | Limite por turno |
| ---- | ------ | ---------------- |
| **Ambiental** | 2+ NPCs relevantes no NOW (context pack / board) | 0–1 troca entre eles, ou 1 micro-decisão. A troca não precisa ter o Ryan como assunto. O tamanho de cada fala vem do ramo da boca, não desta linha. |
| **Passivo** | `*observo em silêncio*`, `espero`, beat sem ação nova | 1–2 trocas NPC↔NPC ou 1 decisão pequena (consultar pulso) |
| **Explícito** | `[Agência NPC]`, `deixem eles decidirem`, `Valk, planeje…` | NPC **executa** o pedido; 1 bloco com resultado concreto |
| **Delegação** | Ryan pede a NPC competente fazer planejamento/logística | NPC devolve **plano fechado**; Ryan só veta ou ajusta se quiser |

---

## 3. Formato de escrita

```markdown
**NARRADOR:** … ambiente …

**Valk:** "…"
**Elias:** "…" *(gesto: aponta a válvula)*

**NARRADOR:** … consequência que Ryan percebe …
```

- Falas: nome em negrito + aspas (no motor solo futuro: `[NPC-F:Valk]`).
- Decisão autônoma: narrar **o que Ryan vê/ouve**, não monólogo interno do NPC.
- **N13:** gesto, fala e o que ficou fechado na **mesma** batida — não três gavetas para o jogador juntar.
- Terminar com **gancho** para Ryan reagir — não fechar a cena com "o que você faz?".

---

## 4. Fluxo do narrador

1. Ler **NOW** em [context_pack_atual.md](../logs/context_pack_atual.md) — quem está presente.
2. Abrir ficha + pulso dos NPCs na cena (ex.: Valk → [ficha](../fichas/nomad%20-%20lena_valk_kane.md) + [pulso](../pulso_do_mundo/crew/valk.md)).
3. Identificar gatilho (ambiental / passivo / explícito / delegação).
4. Resolver **1 gancho** do pulso adaptado à cena (não copiar literal).
5. Se mudou estado → candidato a update (board, relacionamentos) no fluxo normal de sessão.

---

## 5. Exemplo canônico — delegação (caça às aves / Valk)

### Problema observado (anti-padrão)

Ryan quer ir **caçar aves** nas Badlands. Ele pede a **Valk** que faça o **planejamento** (logística, horário, rota, equipamento). A narradora/IA **repete 3–4 vezes** o mesmo diálogo, pedindo de volta a Ryan que escolha rota, horário ou "como prefere planejar" — como se a delegação não tivesse ocorrido.

Isso viola:

- **Delegação executa** (§1)
- **Anti-loop** (§1)
- Competência de Valk (Tactics 4, organização de scav, nomad de estrada — ver ficha)

### Entrada do jogador (exemplo)

> "Valk, quero caçar algumas aves amanhã cedo. Planeja isso para mim — rota, horário, o que levar e quem fica no acampamento."

### Resposta correta (modelo)

**NARRADOR:** Valk para de alinhar o mapa no chão da tenda. Ela não pergunta de volta o que você já delegou — só confere uma última vez o vento na abertura da lona e começa a falar como quem já rodou dezenas de operações assim.

**Valk:** "Amanhã: saída **05h20**, antes do calor. Leva o **Mule** só até o cânion seco — depois a pé, duas horas máximo. Rotas: entramos pelo **leste do acampamento**, contorno da linha de postes queimados; evitamos o trecho aberto depois do meio-dia — Raffen passou ali na semana passada, segundo Rusty."

**Valk:** "Equipamento: rifle leve ou arco — o que você preferir levar, eu cubro munição e kit de campo. **Scout** fica de overwatch no alto do cânion se ele topar; senão, **Rusty** no rádio do acampamento. **Reyes** não precisa saber ainda — é caça, não incursão."

**Valk:** "Eu fico no volante e no perímetro. Você caça; eu não entro na linha de tiro. Volta prevista **10h30**. Se quiser mudar só uma coisa — horário ou quem fica no acampamento — diz agora; senão, amanhã é isso."

**NARRADOR:** Ela dobra o mapa e guarda no coldre lateral do cinto, esperando tua confirmação ou um ajuste pontual — não um segundo planejamento do zero.

### O que o narrador NÃO deve fazer

- Repetir "qual rota você prefere: A, B ou C?" depois que Ryan já pediu o plano.
- Pedir a Ryan que "detalhe o planejamento" quando Valk foi nomeada responsável.
- Fazer Valk indecisa em logística que está no perfil dela (organizou scav de containers, recon, formação de veículos).
- Substituir Valk por NPC inventado na resposta.

### Quando Ryan ainda decide

- **Veto ou ajuste** explícito: "sem Scout", "saímos mais cedo", "quero arco, não rifle".
- **Risco novo** não previsto no plano (sinal de Raffen, clima, ferimento).
- **Segredo de campanha** que Valk não conhece (ex.: não revelar casas modulares — F11).

---

## 6. Exemplo secundário — NPCs entre si (oficina)

Ryan pergunta a Elias; **Elias e Tio Gringo** resolvem a peça entre si enquanto Ryan observa.

**Jogador:** `*observo em silêncio enquanto eles falham da válvula*`

**NARRADOR:** Elias segura o diagrama da destilaria. Tio Gringo já tem a peça na mão antes de você abrir a boca.

**Elias:** "Essa válvula aguenta a pressão do novo condensador?"

**Tio Gringo:** "Aguenta se você não forçar o fluxo na hora do meio-dia. Deixa eu ajustar o flange — meia hora."

**NARRADOR:** Elias assente e anota no canto do quadro. Ryan só precisa decidir se intervém ou deixa o trabalho seguir.

---

## 7. Anti-padrões

| Anti-padrão | Correção |
| ----------- | -------- |
| Ping-pong de planejamento (NPC devolve tarefa ao jogador) | NPC entrega plano; jogador só veta/ajusta |
| Mesmo diálogo 3–4× na sessão | Anti-loop: avançar só com tarefa delegada ou reação escrita |
| Pergunta a Elias, responde outro NPC | Quem foi nomeado responde; outros só se intercalarem de forma natural |
| Troca longa estilo novela sem input | Limitar a 1–2 falas NPC↔NPC por turno (salvo `[Agência NPC]` explícito) |
| Decisão que contradiz board / F11 / L03 | Consultar [board](../board/board_campanha.md) e [fatos_duros.md](fatos_duros.md) |
| **Plateia eterna** (NPC só observa o PC) | Ramo 2 e 3: quando o turno abre, uma coisa já escrita. Reafirmar que continuam onde estão não conta. Ops: anti-plateia no 3º turno |
| **Eco do monólogo** do PC sem delta | N1–N4 do Motor de cena; consolidar ou interrupt |
| Pressão de **outro local** sem canal | Reescrever AGENDA ao mudar de local. Sem canal, quem está na cena não fica sabendo. |

---

## 8. Anti-estagnação multi-contexto (ilustrações)

Regras são genéricas. Tabela = **exemplos de documentação**, não hardcode.

| Contexto | Idle do PC | Avanço correto (NPC/mundo) |
| -------- | ---------- | -------------------------- |
| Pack / acampamento | Hiperfoco em diagrama/projeto (3º turno) | Companheira com tarefa aberta **executa** (ex. alinhar rotina com o líder) e deixa recado; 1 pergunta útil **ou** compressão do projeto (N4) |
| Night City | Mood num bar / motel (3º turno) | Fixer manda mensagem / deadline do job; crewmate resolve micro-logística e volta com **fato** |
| Estrada / base / recon | Silêncio no veículo ou overwatch | Corpo da estrada ou uma coisa já escrita. Relógio de plot só se mudou, e o plot não entra na fala do ramo 3 |

### 8.1 Regressão — monólogo de projeto (anti-eco)

**Entrada (3º turno de monólogo/diagrama):** PC absorto; NPCs presentes com ou sem agenda.

**Correto:** ≤2 linhas de confirmação + (a) consolidar ideia em 1 bloco técnico **e/ou** (b) NPC com agenda sai e age + 1 linha de mundo. Sem reescrever o monólogo.

**Errado:** repetir o monólogo em 2ª pessoa + “ela observa em silêncio / continua, a gente tá ouvindo” por vários turnos.

Detalhe do motor: [diretrizes_narrador.md](diretrizes_narrador.md) §7.1 · AGENDA: [context_pack_atual.md](../logs/context_pack_atual.md)

---

## 9. Referências

- [comandos_jogador.md](comandos_jogador.md) — § H `[Agência NPC]` · § I `[Avançar cena]` / `[Pressão]`
- [diretrizes_narrador.md](diretrizes_narrador.md) — §3, §3.1, **§7.1**
- [pulso_do_mundo/](../pulso_do_mundo/) — ganchos in-scene por NPC
- [fatos_duros.md](fatos_duros.md) — F10