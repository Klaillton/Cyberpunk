# Novo Chat — Procedimento Operacional

**Finalidade:** Abrir um chat novo sem perda de continuidade, com estado canônico no GitHub e um **handoff** colável.  
**Última atualização:** 29 de Julho de 2026  
**Playbook do comando:** [comandos_jogador.md](comandos_jogador.md) § D  
**Tier-0:** [logs/context_pack_atual.md](../logs/context_pack_atual.md) · [fatos_duros.md](fatos_duros.md) · [vozes.md](vozes.md)  
**Narração:** [diretrizes_narrador.md](diretrizes_narrador.md) §7.1 (Motor de cena N1–N7)

---

## 1. Quando usar

| Gatilho | Ação |
| ------- | ---- |
| Zona informativa ctrl ≥ 80 (Controle de chat em [diretrizes_narrador.md](diretrizes_narrador.md); o número não manda trocar) | Se o jogador decidir: Finalizar sessão + gerar handoff + **novo chat** |
| Fim de sessão narrativo | `[Finalizar sessão e gerar resumo]` **e** atualizar handoff |
| Dessincronia entre dispositivos / instâncias Grok | Novo chat com handoff + sync da branch estável |
| Mudança de ferramenta (Grok web ↔ CLI ↔ outro) | Novo chat; **canon = arquivos**, não memória do chat antigo |
| Share Grok atualizado após sessão | Atualizar `sistema/grok_sources.json` + regenerar handoff se necessário |

**Regra absoluta:** memória de chat antigo **não é canon**. Canon = arquivos do repositório na branch `feature/linha-estavel` **após** sync.

---

## 2. Fluxo completo (fim de sessão → chat novo)

```text
[Finalizar sessão e gerar resumo]
        ↓
Atualizar arquivos de estado (board, consequencias, …)
        ↓
Commit + push em feature/linha-estavel
        ↓
Gerar / atualizar logs/handoff_atual.md  ← este procedimento
        ↓
Jogador abre chat NOVO e cola o prompt de abertura (§5)
        ↓
IA faz boot (§4) e confirma data/local/prioridade em 1 frase
        ↓
Continua a cena a partir do gancho do handoff
```

### Comandos do jogador

| Comando | Efeito |
| ------- | ------ |
| `[Finalizar sessão e gerar resumo]` | Resumo em `logs/sessao_resumo_XXX.md` + atualização de estado |
| `[Gerar handoff para novo chat]` / `[Preparar novo chat]` | Só handoff (sem necessariamente fechar a sessão) |
| `[Finalizar sessão e gerar resumo]` + pedido de handoff | Resumo + arquivos + **handoff atualizado** |

Após finalizar, a IA deve **sempre** oferecer/atualizar `logs/handoff_atual.md` se o jogador for abrir chat novo.

---

## 3. O que a IA gera no handoff

Arquivo canônico de continuidade:

| Arquivo | Papel |
| ------- | ----- |
| [`logs/context_pack_atual.md`](../logs/context_pack_atual.md) | **Tier-0** NOW + fatos em vigor (atualizar com handoff) |
| [`logs/handoff_atual.md`](../logs/handoff_atual.md) | **Único handoff vigente** — sobrescrever a cada fim de sessão |
| [`logs/handoff_template.md`](../logs/handoff_template.md) | Esqueleto estrutural (não editar com estado vivo) |
| `logs/sessao_resumo_XXX.md` | Histórico imutável da sessão que acabou |

### Conteúdo mínimo do handoff

1. **Links de boot** — repo, branch, RAW board, RAW última sessão, share Grok (se houver)
2. **Ordem de leitura** — arquivos obrigatórios
3. **Estado in-game** — data, local, período do dia, cena de abertura
4. **O que acabou de acontecer** — bullets da última sessão (sem recontar a campanha inteira)
5. **Norte / pendências** — bloco **NORTE** no pack; `event_queue` = inventário L2; ganchos = AGENDA
6. **Projetos e NPCs quentes** — só o ativo agora
7. **AGENDA DA CENA** — até 3 ganchos do **local atual** no context pack (reescrever se a cena mudou de região/local)
8. **Regras duras** — anti meta-game, Warden, datas canônicas, próximo `sessao_resumo_NNN`, **Motor de cena N1–N7** (não ecoar; delta; pressão só da agenda/queue/NOW)
9. **Prompt colável** — bloco pronto para o jogador colar no chat novo

**Não incluir:** spoilers de notas do narrador, segredos que NPCs não sabem expostos como “o pack já sabe”, inventário completo da campanha.

---

## 4. Boot no chat novo (IA)

Executar **nesta ordem** antes de narrar:

### 4.1 Sincronização / RAW-first

- Repo: <https://github.com/Klaillton/Cyberpunk> · Branch: `feature/linha-estavel`
- Git pull se possível; senão **RAW**  
  `https://raw.githubusercontent.com/Klaillton/Cyberpunk/feature/linha-estavel/<caminho>`

### 4.2 Leitura obrigatória (tiers)

**Tier 0**

1. `logs/context_pack_atual.md`
2. `sistema/fatos_duros.md` (obrigatório)
3. `logs/handoff_atual.md` (prompt / gancho)
4. Último `logs/sessao_resumo_NNN.md`
5. `board/board_campanha.md` só se pack e board divergirem

**Tier 1 (cena do NOW)** — poucos arquivos conforme região (Pack vs NC vs estrada); ver context pack.

**Não** carregar a biblioteca inteira no boot. `logs/chats/` é a conversa arquivada: não entra aqui. Playbooks: [comandos_jogador.md](comandos_jogador.md).

### 4.3 Confirmação (1 frase)

> Boot OK · **[data]** · **[região/local]** · prioridade: **[E0XX]** · próximo resumo: `NNN`

Rodapé OOC da mesma resposta: `ctrl 2/90` (spec: [diretrizes_narrador.md](diretrizes_narrador.md) — Rodapé OOC).

Antes da primeira frase, conferir a porta da cena no nó ou na nota. `fechada`: só quem a nota pôs. `aberta`: corpos já escritos no card, função sem nome. Aberta sem corpos: dizer que o card está fino e parar. Não nasce NPC novo no turno.

Só então narra o gancho de abertura (ou aguarda o jogador, se o prompt pedir).

### 4.3.1 Motor de cena (sempre)

- Seguir **N1–N13** em [diretrizes_narrador.md](diretrizes_narrador.md) §7.1 · [motor_cena_1pager.md](motor_cena_1pager.md). **N13:** situar a informação ([§5.2](diretrizes_narrador.md)).
- Rodapé OOC `ctrl N/90` em **toda** resposta (boot = `ctrl 2/90`).
- Bloco **MOTOR** do context pack é **obrigatório** no tier-0 (Refresh também o reinstala).
- Usar **AGENDA DA CENA** do context pack (local atual) como fonte de pressão se a cena estagnar. Momento importante usa o nó do **META-ROTEIRO** e a nota de saída. Escondida não congela quem a nota diz que a cena veio resolver. Sem nó e sem nota, não inventar o evento. Refresh reabre esse bloco com o pack.
- **Temperatura NPC:** NOW/handoff vence o default da ficha (ninguém “esfria” no boot se residual íntimo estiver alto). **Anti-máquina:** narrar a pessoa, não o patch; relógio só se mudou; sem glosa na prosa.
- **Não ecoar** o jogador; OPERAÇÃO = **resultado primeiro**; delta ≥60%; **VIAGEM limpa = fechar chegada** se o destino está no nó, na nota ou num card de `set_lugares.md` (N9). Fora desses três não vira lugar. NPCs com agenda **executam** tarefa já escrita.
- Se o chat anterior estava em modo eco: este **novo** chat é a correção principal — não reabrir o thread antigo.

### 4.4 Share Grok (opcional)

- Shares listados em `sistema/grok_sources.json`
- Share = memória narrativa auxiliar; **em conflito, o arquivo do repo vence**

---

## 5. Prompt de abertura (padrão)

O jogador cola no chat novo o bloco **“Prompt de abertura”** de [`logs/handoff_atual.md`](../logs/handoff_atual.md).

Se o handoff estiver desatualizado, a IA deve:

1. Ler `board` + último `sessao_resumo_*` + `event_queue`
2. Regenerar `logs/handoff_atual.md` com este procedimento
3. Pedir confirmação antes de commit (salvo o jogador já ter autorizado)

### Prompt mínimo de emergência (sem handoff)

```text
Campanha Cyberpunk RED solo — Ryan "Wireghost" Voss.
Repo: https://github.com/Klaillton/Cyberpunk · branch feature/linha-estavel
Canon = arquivos do repo após sync. Leia logs/handoff_atual.md; se faltar, board + último sessao_resumo_*.
Confirme data/local/prioridade em 1 frase e continue a cena.
Sem meta-game. Warden = drone terrestre scorpion-like.
```

---

## 6. Como gerar/atualizar o handoff (checklist da IA)

Após sessão (ou sob comando `[Gerar handoff para novo chat]`):

- [ ] Confirmar número da **última** sessão (`sessao_resumo_XXX`) e da **próxima**
- [ ] Copiar data/local/prioridade de `board/board_campanha.md`
- [ ] Resumir eventos da última sessão (5–12 bullets)
- [ ] Listar pendências de `event_queue.md` (IDs ativos)
- [ ] Projetos em andamento (tabela curta)
- [ ] NPCs quentes + 1 linha cada
- [ ] Regras duras (Warden, segredos, datas)
- [ ] Cena de abertura explícita (“continuar em…”)
- [ ] Links RAW + share atual (`grok_sources.json` part mais recente)
- [ ] Escrever **Prompt de abertura** colável completo
- [ ] Sobrescrever `logs/handoff_atual.md` (não criar `handoff_011.md` em série — o vigente é sempre `_atual`)
- [ ] Atualizar `sistema/registro_arquivos.md` se for a primeira vez do procedimento
- [ ] Commit/push **somente** com confirmação do jogador (exceto se já pediu explicitamente)

---

## 7. Regras duras de continuidade

| Tema | Regra |
| ---- | ----- |
| Canon | Arquivos na branch estável > handoff > share > memória de chat |
| Datas | Usar calendário do **board** (ex.: julho/2026); corrigir datas erradas do chat Grok |
| Warden | Drone **terrestre** scorpion-like (não voador) |
| F10 | Quem está na cena não sabe a cena anterior. Suspeita não é fato. O narrador saber não conta. Texto: [fatos_duros.md](fatos_duros.md) |
| Segredos | Ex.: casas modulares — só quem o jogador revelou |
| Resumos | `logs/sessao_resumo_XXX.md`; próximo número em `registro_arquivos.md` |
| GitHub | Não commit/push sem confirmação explícita (salvo pedido explícito no turno) |

---

## 8. Relação com outros procedimentos

| Momento | Procedimento |
| ------- | ------------ |
| Atualizar estado pós-sessão | [como_atualizar_arquivos.md](como_atualizar_arquivos.md) |
| Resumo estruturado | [diretrizes_ia.md](diretrizes_ia.md) § Resumo de Sessão + `logs/sessao_resumo_template.md` |
| Passou 1+ dia in-game | [pulso_procedimento.md](pulso_procedimento.md) |
| **Abrir chat novo** | **Este arquivo** + [handoff_atual.md](../logs/handoff_atual.md) |
| Boot geral da IA | [instrucoes_projeto.md](instrucoes_projeto.md) |

---

## 9. Manutenção deste procedimento

- Revisar quando mudar branch canônica, URL do repo ou estrutura de pastas.
- Ao criar o handoff, **não** duplicar o board inteiro — handoff é ponte, não source of truth.
- Se o chat novo “alucinar” estado antigo: mandar re-ler RAW do board + `handoff_atual.md`.

---

## Referências

- [Handoff atual](../logs/handoff_atual.md) · [Template handoff](../logs/handoff_template.md)
- [Instruções do Projeto](instrucoes_projeto.md) · [Diretrizes IA](diretrizes_ia.md) · [Como Atualizar](como_atualizar_arquivos.md)
- [Board](../board/board_campanha.md) · [Dashboard](dashboard_contexto.md) · [Registro](registro_arquivos.md)
- [Grok sources](grok_sources.json) · [Última sessão](../logs/sessao_resumo_010.md)
