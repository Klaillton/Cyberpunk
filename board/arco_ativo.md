# Arco ativo (L1) + Off-screen de NPCs

**Finalidade:** dar **norte de progressão** sem trilho fechado.  
**Não é tier-0 completo** — o narrador lê sob demanda quando a cena estagna ou o arco avança.  
**Índice no boot:** bloco **NORTE** em [context_pack_atual.md](../logs/context_pack_atual.md) (curto / médio / longo / fora). Este arquivo = operação L1. **Não** copiar os bullets do pack aqui.  
**Inventário longo prazo:** [event_queue.md](../event_queue.md).  
**Atualizado:** ~11/08/2026 (pós-036) · sessão vigente **036** · próxima **037**  
**Direção macro:** [campanha/plano_diretor.md](../campanha/plano_diretor.md) e [campanha/arcos/](../campanha/arcos/). Não é NOW. O pack vence a cena. Hipótese da pasta campanha não entra na boca.

---

## 0. Regras do arquivo (hard)

| # | Regra |
| - | ----- |
| 1 | **1 arco em foco** por vez (os outros = 1 linha em “Filas”). |
| 2 | Batidas são **possíveis**, não obrigatórias. Jogador pode ignorar. |
| 3 | **Idle default:** se o PC não puxa por ≥1 sessão ou mood ≥3 turnos sem delta → usar **default se idle** do arco (não inventar plot fora da tabela). |
| 4 | **Fora de cena:** NPC off-screen só aparece no que Ryan pode perceber (rádio, boato, encontro, tempo). Isto não dá a quem está em cena o conteúdo de outra cena (F10). |
| 5 | **Sem retcon.** Fail-forward ok. Não forçar combate só para destravar. |
| 6 | Atualizar este arquivo no **Finalizar** se a fase do arco mudou. Se o objetivo L1 mudou, 1 linha no **NORTE médio** do pack. |

---

## 1. Camadas (modelo genérico — reutilizar sempre)

| Camada | Horizonte | Onde vive | Uso |
| ------ | --------- | --------- | --- |
| **L0 Cena** | esta sessão / horas | AGENDA + **NORTE curto** no pack | Anti-estagnação local |
| **L1 Arco ativo** | 1–3 sessões | **este arquivo §3** · índice **NORTE médio** no pack | Norte de progressão |
| **L2 Filas** | semanas | `event_queue.md` | E0XX prioritários |
| **L3 Temas** | longo prazo | §5 abaixo · índice **NORTE longo** no pack | Frentes estáveis |

---

## 2. Protocolo OFF-SCREEN (genérico — qualquer NPC)

> Use sempre que um contato/NPC relevante **não está na cena** mas o arco depende dele.  
> Não precisa de cena dedicada: basta o narrador **saber o que estão fazendo** e liberar batida quando o relógio ou a AGENDA pedirem.

### 2.1 Tabela (preencher / atualizar por arco)

| NPC / canal | Onde (off-screen) | O que está fazendo (1 linha) | Por que ainda não responde / não aparece | Relógio (quando algo muda) | Como Ryan pode perceber | Se idle do PC → default |
| ----------- | ----------------- | ---------------------------- | ---------------------------------------- | -------------------------- | ----------------------------- | ----------------------- |
| *(exemplo)* | NC / Pack / estrada | … | ocupado / risco / sem sinal / escolha | ex.: +1 dia in-game | rádio, boato, encontro | … |

### 2.2 Estados de canal (genérico)

| Estado | Significado | Narrador pode… |
| ------ | ----------- | -------------- |
| **Mudo (aguardando)** | Mensagem pode ter chegado ou não; sem ACK | Confirmar silêncio útil **1×**; não repetir “canais mudos” como filler |
| **Ocupado** | NPC viu / priorizou outra coisa | Atrasar resposta; depois 1 batida parcial |
| **Risco / OPSEC** | Responder agora é perigoso | Resposta curtíssima, janela curta, ou intermediário |
| **Em trânsito** | Indo a ponto X | Chegada vira batida de tempo |
| **Ativo (agenda própria)** | Faz algo que muda o tabuleiro sem o PC | Resultado chega por canal plausível |
| **Respondido** | Contato estabelecido | Fechar estado; atualizar arco |

### 2.3 Regras de batida off-screen

1. **Todo contato quente tem linha na tabela §2.1** enquanto o arco depender dele.  
2. Silêncio **não é vazio**: o NPC está em um estado da §2.2.  
3. Após **1 noite** ou **1 sessão** de espera sem decisão do PC → liberar **1** de:  
   - resposta parcial / recusa / “me liga em X”; **ou**  
   - confirmação *útil* de silêncio + custo de tempo; **ou**  
   - NPC *presente* (Valk/Lira) propõe próximo passo com horário.  
4. **Proibido:** coreografia de idle (encher cantil / olhar fogo) como substituto de batida de arco.  
5. **Proibido:** inventar NPC novo só para carregar a resposta (usar contatos já no SoT).

### 2.4 Frases-modelo (anti-filler)

- **Bom:** “Canal morto de verdade — sem carrier.” Valk (residual alto, sem caderno): *“Ainda nada. Vem.”* Ou, se o plano ainda estiver aberto: *“Espera o recado ou move amanhã cedo?”*  
- **Bom:** “Um burst de 3s, protocolo errado, morre. Não é a **Lina ‘Sparrow’ Park**; é ruído de outro tráfego.”  
- **Ruim:** “Canais ainda mudos. Estrelas. Água. Warden quieto.” (sem decisão / sem custo)

---

## 3. L1 — Arco em foco agora: semana de despedida no Pack

| Campo | Valor |
| ----- | ----- |
| **ID** | E015 resolvido. Debrief Reyes feito. E019 olaria concluída. A semana de despedida não tem resultado marcado |
| **Fase** | ~11/08/2026, tarde. Tenda. Conversas com Sasha e Lira feitas. Esclarecimento da porta de NC feito, e só entre Ryan e Valk |
| **Local do PC** | Tenda do Pack. Ryan e Valkirya. Porta fechada |
| **Objetivo do arco** | Dar espaço à semana que ele escolheu. Partir ao fim dela é dele. Ninguém cobra nem transforma a permanência em obrigação |
| **Fora de foco (1 linha)** | Canal reserva existe e não foi usado. Steel sem contato e sem custo. BT latente. E020 continua conceito. Base fora. Não reabrir debrief, caixa 101, canyon ou SOP Condor |

### 3.1 Batidas possíveis (ordem flexível)

| # | Batida | Gatilho típico | Resultado possível (exemplos) |
| - | ------ | -------------- | ----------------------------- |
| B1 | **Decisão 25/07** | **feita** (cânion) | — |
| B2 | **Resposta de contato** | relógio off-screen **Steel** ou **Sparrow** (pessoas) | Resposta parcial · “não agora” · janela · silêncio *útil* com custo |
| B3 | **Movimento Badlands** | após B1 “move” | Chegada a próximo ponto (N9); 0–1 anomalia só se AGENDA/SoT |
| B4 | **Entrada / borda NC** | rota definida | Heat leve, escolha de entrada, não dump de plot |
| B5 | **Rede NC** | contato ok | Kaz / intermediário / Doc Moreau (E011) / crew |
| B6 | **Assunto pessoal Ryan** | em NC | sem fechar Pack; 1–2 cenas, não monólogo eterno |
| B7 | **Coleta Condor** | 30/07 15h–17h | **Feita** — 1º pacote anônimo; intermediário 48–72h |
| B8 | **Dead drop 101** | 03/08 meio-dia | **Feita** — chip lacre + tira hop NC 05/08 21h |
| B9 | **Hop NC** | 05/08 após 21h | **Feita** (032) — Sparrow levou ao motel; Kaz chamou; token gasto |

### 3.2 Default se idle (PC não puxa)

Ordem fixa — narrador pega **1 item por bloco de idle**, não a lista inteira:

1. **Ninguém cobra a partida.** Se ele ficar na tenda, a Valk traz uma coisa já dela. Sem lista. **Sem** hop na boca. **Sem** caderno. **Sem** reabrir a caixa.  
2. **Canal reserva:** existe. Não chama ninguém nesta tenda.  
3. **Pátio ou oficina:** se ele for, quem já está no lugar pode falar. Sem discurso de despedida.  
4. **Cutter:** recon e debrief feitos. Sem raid. Destino e estado atual desconhecidos. Sem vigilância contínua.

### 3.3 Off-screen agora (E015) — instância da §2.1

| NPC / canal | Onde | O que está fazendo | Por que sem resposta (ainda) | Relógio | Como Ryan percebe | Default se idle |
| ----------- | ---- | ------------------ | ---------------------------- | ------- | ----------------- | --------------- |
| **Kaz “The Broker”** | Night City, **escondido** | Canal reserva com Ryan e Sparrow. Não oferece job pelo retorno | Não aparece no Pack | Quando conectar no servidor | Mensagem no canal reserva | Não puxar para a estrada nem para a tenda |
| **Marcus “Steel” Rivera** ([ficha](../fichas/npc/marcus_steel_rivera.md)) | NC | Sem contato na 032 | Fora do canal reserva. Sem custo escrito | Lacuna | Não inventar o motivo | **Pessoa**, não sistema; ≠ Echo Rivera |
| **Lina “Sparrow” Park** ([ficha](../fichas/npc/lina_park.md)) | NC | Falou na 032 e levou ao motel | No canal reserva. Não está no Pack | Quando conectar no servidor | Mensagem no canal reserva | **Pessoa** (handle Sparrow); **não** drone/sistema |
| **Crew NC** (Alex, Reina, Stitch, Jax, Echo, Leopold) | NC (off) | Cada um na própria rotina. A casa existe. Não estão reunidos à espera | Ryan não ocupou a casa | Até o NOW ser a casa | Não narrar no Pack nem no caminho | Não puxar para a estrada nem para a sala |
| **Pack** (Reyes, Tio Gringo, Node) | Badlands | Rotina. Olaria operacional. Destilaria: pequena produção experimental de bebida destilada, sob Elias | Ryan está na tenda | Sem debrief pendente | Se ele for ao pátio ou à oficina, quem já está pode falar. Sem discurso | Não cobra a partida |

**Nota de mestragem:** **Steel** e **Sparrow** são **NPCs humanos**. Sparrow já falou. Steel segue sem contato, fora do canal, sem custo: não inventar o motivo. Kaz segue escondido e alcançável pelo canal reserva, não em pessoa no Pack. O debrief fechou na chegada ao Pack. A cena agora é a tenda. A partida não é missão. Não narrar “Sparrow” como modo/Agent/protocolo.

### 3.4 O que **não** fazer neste arco (agora)

- Inventar **segundo** combate Raffen/BT hoje (Cutter = um corte após o céu, Reyes).  
- Reabrir a caixa da 101 ou fingir o chip ainda lacrado.  
- Revelar paradeiro exato de Kaz sem a nota de saída ou sem canal já escrito.  
- Transformar Lira/Sasha em tutorial eterno no lugar de B2.  
- Eco de mood / música como substituto de batida de arco.  
- Reabrir Valk como CO / caderno de 3 itens / “cobra o plano” — especialmente no boot.

---

## 4. L0 — AGENDA sugerida (espelho; SoT da cena = context pack)

> Se o pack divergir, **vence o pack**. Rascunho alinhado ao Pack pós-026.

| # | Gancho com conteúdo | Quem age se idle | Ação concreta |
| - | ------------------- | ---------------- | ------------- |
| 1 | Debrief Reyes (corte 027) | Reyes / Valk | Reyes puxa o debrief |
| 2 | Canal reserva | ninguém na estrada | Existe. Não chama Kaz nem Sparrow aqui |
| 3 | Folga Pack até a janela | Valk / Pack | SHOW tenda ou refeitório |

---

## 5. L3 — Temas de longo prazo (estáveis)

> Índice de 1 linha: pack **NORTE longo**. Esta tabela = frentes. Soft / spoiler: [ideas_concepts](../ideas_concepts/README.md) (não boot).

| Frente | Estado 1 linha |
| ------ | -------------- |
| Pack / casas / Node / olaria | Autonomia crescente; Ryan pode voltar depois de NC |
| Biotechnica (E001/E006) | Latente |
| Raffen (E008) | Heat residual, não chase ativo |
| Crew / polycule / NC | Reencontros **após** E015 / crew montada; fases **opcionais** ([polycule](../relacionamentos/crew_polycule_ryan_valk_alex_reina.md)) |
| Doc Moreau (E011) | Visita com Valk em NC; lore pesado / BD 7 anos **bloqueado** até condições (ficha Doc) |
| Latentes / procedural | Pista sob crisis — [gatilhos](../fichas/notas_narrador/ryan_gatilhos_memorias.md); soft [ideas_concepts](../ideas_concepts/README.md) |
| Ideia Reyes (cobra mimética, E020) | Conceito 020 (era bola); tempo livre; **não** apresentada |

---

## 6. Checklist rápido (narrador, 5s)

```text
[ ] Fase do arco ainda correta?
[ ] Off-screen dos contatos quentes preenchido (não “sumidos”)?
[ ] Idle? → default §3.2 / protocolo §2 — 1 batida com conteúdo
[ ] Delta ≥60%? Sem eco de mood do PC
[ ] SHOW relacional (§7) se Lira/Sasha/Valk em foco
[ ] Local novo / ação no terreno? → bloco AMBIENTE ([cena_ambientacao_ganchos.md](../sistema/cena_ambientacao_ganchos.md))
[ ] Gancho final com conteúdo (não “o que você faz?” vazio)
[ ] F10: esta boca não sabe a cena em que não esteve? Suspeita não saiu como fato?
```

---

## 7. Batidas-modelo relacionais (estado 034 — SHOW)

> **Uso:** quando o PC abre espaço ou o turno fica aberto. **Um assunto:** uma vontade já escrita. Reafirmar o corpo não é esse assunto. O assunto pode ser uma fala inteira do ramo. Sem fala obrigatória e sem atividade inventada. Chip, Reyes e hop ficam fora da boca do ramo 3. Não empilhar três agendas.  
> Valk **não** resume o progresso das outras — elas **mostram**.  
> Ambientação de lugar: [cena_ambientacao_ganchos.md](../sistema/cena_ambientacao_ganchos.md).

### 7.0 Estado emocional (SoT curto pós-034)

| Quem | Onde está na cabeça | O que já aconteceu | Próximo passo orgânico |
| ---- | ------------------- | ----------------- | ---------------------- |
| **Valk** | Residual íntimo alto; tenda 10/08; noite quieta | Debrief feito; olaria entregue; destilaria com o Elias | Ramo 3 na tenda; descanso; ninguém cobra a partida; **não** reabrir jantar/caixa/canyon |
| **Lira** | Residual positivo; porta NC fechada 029 | Off-screen no Condor | **Fala própria** quando pousar |
| **Sasha** | Residual positivo; porta NC fechada 029 | Off-screen no Condor | Residual (ajuda/distância) — não sumir |

### 7.1 Boca — ramo antes da frase (obrigatório no boot)

Ramo 1 fica curto. Nos ramos 2 e 3 o tamanho varia. A ficha escolhe o vocabulário. O ramo de cima não vaza para o de baixo. Um exemplo por ramo mostra um jeito de pessoa. Não copiar frase, sequência, molde, tamanho nem assunto.

**Ramo 1 — Rádio / operação / combate.** Job, ou o Pack ouvindo o trabalho. Curta, seca, pessoa. Resultado primeiro. A confirmação da ação cabe no gesto, não na boca.

*“Contato no leste, abort no rádio. Eu na porta. Tu marca o tempo.”*

Plano já fechado (trava 023): não reabre. Uma confirmação: *“Continua o combinado. Eu vou com você.”*

**Ramo 2 — Pack social.** Refeitório, oficina, pátio, corredor, Reyes, Mule parado. Conversa. Responde ao sentido, não a cada frase. Pode ignorar um detalhe, cortar ou voltar ao que lhe pegou. Pode ter mais corpo. O lugar da frase escolhe o ramo, mesmo que o boot tenha aberto na tenda. Reyes não fala como Valkirya. Sasha não devolve briefing. Lira fala pelo Quer agora dela.

*“Camp eu não tenho. Corredor, sim. O céu amanhã me diz onde corto — um, não um raid. Tu some de novo no mesmo dia. A 101 não é minha estrada.”*

**Ramo 3 — A sós.** Tenda, banho, cama, banco do Mule. Um assunto. Responde ao sentido, não a cada frase. Repetir o que ele disse, mesmo com outras palavras, não conta. Quieta uma vez pode. Selo de duas frases não serve. Chip, Reyes e hop não entram nesta boca. Humor seco, sem despacho, sem menu. Ele veta ou ajusta. Sem molde. Fala, ato ou silêncio. Corpo a mais, quando houver, é lugar ou gesto, não discurso.

Sem modelo para copiar.

**Teste:** repetir o que ele disse, mesmo com outras palavras, falha. A frase responde ao sentido, não a cada frase. Não fecha em carimbos nem numa alternativa para lhe devolver o turno. Carinho não exige carinho de volta. Relato só se a cena pedir. Gesto e pausa podem contar, e não são turno obrigatório. Não há molde de gesto, olhar, expressão, fala e lugar. O turno pode abrir na fala, no ato ou no silêncio. Não devolve o gesto dele ponto por ponto. Não inventa recusa, humor, afeto, conflito nem atividade nova só para variar. O mesmo selo de aceitar ou de recusar não volta em todo turno. Concordar e parar conta como esse selo. Reafirmar que continuam onde estão não é turno. Quieta uma vez pode. A mesma quietude reimpressa falha. Quando ele fecha um assunto, oferece tempo ou cala, a vez é de quem está ali, com uma coisa do Quer agora. Sem fala obrigatória e sem atividade inventada. Exemplo não se copia. O lugar não fecha o turno. Silêncio não pede gesto. Curta não é natural. Longa não é fundo. O grande pode ocupar mais. O pequeno fica pequeno. Variedade não é cota. Um traço do corpo não é o humor fixo. Cada ficha no próprio ritmo. Gesto ou frase que já entrou não volta no turno seguinte. Lugar e gesto, quando entram, não são lista.

**Conteúdo proibido em qualquer ramo.** Não muda o tamanho.

- Ultimato: “três coisas”, “sem isso eu não top”, “eu decido”, “fecha antes de dormir”, caderno de condições.
- “Herói” / “herói solitário” (F15).
- Tom de CO, glosa de regra (“não é ordem”, “sem briefing”), silêncio de castigo no lugar de fala.
- Frase-rádio como única fala: “Corte.” / “Reyes.” / “Agora.”

Acordo 019 = **uma pergunta** antes de vetar. Idle de arco não é ela virar CO. Ryan pode cortar; ninguém copia o corte.

---

## Referências

- [context_pack_atual.md](../logs/context_pack_atual.md) · [event_queue.md](../event_queue.md) · [board_campanha.md](board_campanha.md)  
- [cena_ambientacao_ganchos.md](../sistema/cena_ambientacao_ganchos.md) · [motor_cena_1pager.md](../sistema/motor_cena_1pager.md) · [npc_agencia_cena.md](../sistema/npc_agencia_cena.md)  
- [sessao_resumo_023.md](../logs/sessao_resumo_023.md)  
- Soft longo prazo: [ideas_concepts/README.md](../ideas_concepts/README.md) (não boot)
