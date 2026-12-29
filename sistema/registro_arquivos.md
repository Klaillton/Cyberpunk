# Registro de Arquivos do Projeto - Cyberpunk RED

**Última atualização:** 2026-12-29 (sessão 036: despedidas Sasha/Lira, intimidade tenda, esclarecimento porta NC; sessão jogável 037)

Este arquivo é o **índice central** do projeto. A IA deve consultá-lo primeiro para identificar onde buscar cada tipo de informação.

---

## Guia de Consulta Cruzada

Use esta tabela para saber **qual arquivo abrir** conforme o tipo de informação necessária.

| Preciso de… | Arquivo principal | Arquivos relacionados |
| ----------- | ----------------- | --------------------- |
| Estado narrativo atual (missão, local, NPCs ativos) | `board/board_campanha.md` | `sistema/dashboard_contexto.md`, `consequencias/consequencias_persistentes.md` |
| Resumo rápido para início de sessão | `sistema/dashboard_contexto.md` | `board/board_campanha.md`, `reputacao.md`, `heat.md`, `event_queue.md` |
| Impactos permanentes de eventos passados | `consequencias/consequencias_persistentes.md` | `board/board_campanha.md`, `logs/sessao_resumo_*.md` |
| Reputação com facções/NPCs | `reputacao.md` | `relacionamentos/faccao_relacionamentos.md`, `facoes/` |
| Exposição / perseguição | `heat.md` | `event_queue.md`, `consequencias/consequencias_persistentes.md`, `sistema/echo_exposicao.md` |
| Vazamento Media (Echo) / Void List | `sistema/echo_exposicao.md` | `heat.md`, `reputacao.md`, ficha Echo · kit caveira/espartana **§7.1** · **Uncredited** = saída **F24**, não job |
| Eventos pendentes no mundo | `event_queue.md` | `board/board_campanha.md`, `board/arco_ativo.md`, `consequencias/consequencias_persistentes.md` |
| Arco em foco (L1) + NPCs off-screen | `board/arco_ativo.md` | `logs/context_pack_atual.md` (**NORTE** + AGENDA), `event_queue.md` |
| Ambientação / ganchos / imagem opcional | `sistema/cena_ambientacao_ganchos.md` | `motor_cena_1pager.md`, `arco_ativo.md` §7 |
| Planta curta de lugar recorrente | `sistema/set_lugares.md` | O pack traz só o § do NOW. `[Carregar cena: <tag>]` abre esse §. Tabela `Onde achar` no topo. A safehouse de NC **não** é tag. `deposito_ryan` **não** abre até a revelação |
| Nota de saída (como a pendência ou o job pode fechar) | `sistema/roteiro_pendencias.md` | **Não é boot.** `[Carregar cena: e015]` abre o §. A saída ativa também está no nó do pack. Finalizar reescreve. Job: seção no `logs/job_template.md` |
| **Safehouse da crew (planta futura, não ocupada)** | `fichas/notas_narrador/safehouse_planta_futura.md` | **Não é SET NOW.** Crew ainda não se reuniu. Não é boot. `[Carregar cena]` abre só quando o NOW for a casa. ≠ casa-protótipo da sessão 011 · ≠ Red Mercury |
| Soft-canon / refinamentos futuros (não tier-0) | `ideas_concepts/README.md` | polycule, gatilhos, Moreau — **não** boot |
| Situação financeira | `economia.md` | `board/board_campanha.md`, `logs/downtime_ryan.md` |
| Relações do protagonista | `relacionamentos/ryan_relacionamentos.md` | `relacionamentos/mapa_relacional_geral.md`, `relacionamentos/crew_relacionamentos.md` |
| Relação Valk | `relacionamentos/lena_valk_kane_relacionamentos.md` | `ryan_relacionamentos.md` |
| Dinâmica entre membros da crew | `relacionamentos/crew_relacionamentos.md` | `relacionamentos/mapa_relacional_geral.md` |
| Arco romântico futuro (polycule) | `relacionamentos/crew_polycule_ryan_valk_alex_reina.md` | `relacionamentos/crew_relacionamentos.md`, arquivos individuais |
| Relações com facções | `relacionamentos/faccao_relacionamentos.md` | `facoes/pack_badlands.md`, `facoes/faccoes_geral.md`, `reputacao.md` |
| Hub de personagens (onde achar cada NPC) | `relacionamentos/mapa_relacional_geral.md` | `fichas/`, `relacionamentos/*_relacionamentos.md` |
| Ficha mecânica de personagem (crew) | `fichas/<personagem>.md` | Relacionamento correspondente em `relacionamentos/` |
| NPC secundário (personalidade + eventos) | `fichas/npc/<slug>.md` | [mapa_relacional_geral.md](../relacionamentos/mapa_relacional_geral.md), facção/job/sessão |
| **Sparrow** (Lina Park) | `fichas/npc/lina_park.md` | Falou na 032 · canal reserva · não está no Pack |
| **Steel** (Marcus Rivera) | `fichas/npc/marcus_steel_rivera.md` | Sem contato na 032 · fora do canal · ≠ Echo Rivera |
| **Nia Brooks** | `fichas/npc/nia_brooks.md` | Círculo da Alex · off-screen NC · retrato `imagens/nia_brooks.png` · não é triângulo com a Valk |
| Detalhes de facção ativa | `facoes/pack_badlands.md` | `relacionamentos/faccao_relacionamentos.md`, `reputacao.md` |
| Facções menores / superficiais | `facoes/faccoes_geral.md` | `relacionamentos/faccao_relacionamentos.md` |
| Atividades de downtime do Ryan (o que ele fez) | `logs/downtime_ryan.md` | `board/board_campanha.md`, `fichas/techie - ryan_wireghost_voss.md` |
| Ideias e spec dos projetos do Ryan | `logs/projetos_ryan.md` | `logs/downtime_ryan.md`, `event_queue.md` (E019). Não é boot. Finalizar não reescreve; só status ou fato novo |
| **Guarda-roupa / visual por ocasião (Ryan)** | `fichas/ryan_guarda_roupas.md` | `imagens/ryan/guarda_roupas/`, ficha techie |
| **Guarda-roupa / peças por ocasião (feminino)** | `fichas/crew_guarda_roupas.md` | `imagens/crew/guarda_roupas/` — foco em **roupa**, não personagem da foto |
| **Quem está vestindo o quê agora** | `fichas/notas_narrador/crew_vestindo_agora.md` | `fichas/notas_narrador/roupa_por_ocasiao.md`, context pack NOW |
| **Projeto futuro armadura Reina (não canônico)** | `fichas/reina_armour_project.md` | Ficha Reina; escudo do Estágio 2 no mesmo arquivo (SP 15, 20 HP/cartucho, 4 cartuchos, 80 HP, sem HP na placa; não canônico); `imagens/reina/reina_armour_1.jpg` · `_2.jpg` · `reina_bursts.jpg` — **só após ATIVO** |
| **Projeto futuro moto Reina (não canônico)** | `fichas/reina_byke_project.md` | Ficha Reina; `imagens/reina/bike9.jpg` — **só após ATIVO** |
| Background e gatilhos do Ryan (narrador) | `fichas/notas_narrador/ryan_background_completo.md` | `fichas/notas_narrador/ryan_gatilhos_memorias.md`, `fichas/techie - ryan_wireghost_voss.md` (Elisa "Doc" Moreau) |
| **Veículos, depósito e ex do Ryan (narrador)** | `fichas/notas_narrador/ryan_veiculos_relacoes.md` | 6 carros + 4 motos · fora da safehouse · Valk não sabe · ≠ depósito do Pack · Helena ≠ Helena Ward · Reina não é ex · não é boot |
| Curiosidade: valor agregado ao Pack (estimativa) | `fichas/notas_narrador/ryan_valor_pack.md` | **Não** é ledger; Ryan não sabe; [economia.md](../economia.md) |
| Background Valkirya (narrador) | `fichas/notas_narrador/lena_valkyria_kane_background.md` | Backstory ≠ mesa; upgrades Mule = campanha |
| Background Alex (narrador) | `fichas/notas_narrador/alex_specter_kane_background_consolidado.md` | Janus **F22**; backstory ≠ mesa; `backstory.md` = ponte; vida em NC = §D, uso na ficha; off-screen |
| Background Reina (narrador) | `fichas/notas_narrador/reina_bearclaw_morales_background.md` | Braços / Doc / Stitch; backstory ≠ mesa; reencontro parked |
| Background Echo (narrador) | `fichas/notas_narrador/emilia_echo_rivera_background.md` | Backstory ≠ mesa; Void List; ≠ Steel Rivera (F20); vida em NC = §D; Delilah ≠ colega do metrô; Riggs ≠ Tomas do Pack; Norville ≠ Correção Editorial |
| Background Jax (narrador) | `fichas/notas_narrador/jax_razor_kane_background.md` | Combate ≠ guerra; placar; Militech = carreira ≠ vendetta; ≠ mesa; off-screen NC |
| Background Leopold (narrador) | `fichas/notas_narrador/leopold_habsbruck_background.md` | Prometheus; chama de três linhas; teia Habsbrück / avó / Kaz / Zoners = nota; §D Tomas Rhee ≠ Tomas do Pack ≠ Riggs; Mara Velez ≠ Mara recruta; Silas Vane idade aberta; cliente de Kaz sem nome; ≠ Echo; **F23**; off-screen NC |
| Background Kaz (narrador) | `fichas/notas_narrador/kaz_broker_takahashi_background.md` | Matching, não milagre; origem = clínica/Santo Domingo, **não** traição; Rosa/Mik/Nadia Chen **não voltam** (≠ Nádia Oliveira da Stitch); Operator **6** = procedimento, não lista de nomes; ≠ mesa; off-screen NC |
| Background Stitch (narrador) | `fichas/notas_narrador/stephania_stitch_background.md` | Backstory ≠ mesa; ≠ Doc Moreau (F04); vida, Vlad/Darius e contatos = §7–10; Nádia Oliveira ≠ Dr. Patch ≠ Nadia Chen |
| Ficha Leopold (Rockerboy) | `fichas/rockerboy - leopold_habsbruck.md` | CI **6** · 62 stats · 100 skills · fashionware; rel [leopold_habsbruck_relacionamentos.md](../relacionamentos/leopold_habsbruck_relacionamentos.md); pulso `pulso_do_mundo/crew/leopold.md`; chama `imagens/leopold/prometheus_flame.jpg` |
| Histórico de sessão | `logs/sessao_resumo_XXX.md` | Arquivos listados na seção "Arquivos Atualizados" de cada resumo |
| Conversa da sessão (arquivo) | [logs/chats/sessao_NNN.md](../logs/chats/README.md) | `[Finalizar]` + `scripts/exportar_chat.py`. Não é cânone. **Não** é boot. Não ler ao abrir chat. O cabeçalho liga o resumo |
| Rascunho de fato no meio da sessão | `logs/notas_sessao.md` | `[Anotar]` playbook L. Não é cânone. Finalizar lê e esvazia |
| Detalhes de job / gig concluído | `logs/job_XXX_*.md` | `logs/sessao_resumo_*.md`, `consequencias/consequencias_persistentes.md`, `heat.md` |
| Incidente narrativo marcante (combate, confronto) | `logs/incidente_XXX_*.md` | `consequencias/consequencias_persistentes.md`, `event_queue.md`, sessões |
| Instruções do projeto (boot) | `sistema/instrucoes_projeto.md` | `diretrizes_ia.md`, este arquivo |
| Regras da IA (boot sequence) | `sistema/diretrizes_ia.md` | `instrucoes_projeto.md`, este arquivo |
| Regras do narrador | `sistema/diretrizes_narrador.md` | `sistema/diretrizes_ia.md`, **§7.1 Motor de cena** |
| Motor de cena (1 página anti-eco) | `sistema/motor_cena_1pager.md` | context pack bloco MOTOR, `comandos_jogador.md` § J |
| NPCs agem / falam entre si na cena (delegação, anti-loop) | `sistema/npc_agencia_cena.md` | `diretrizes_narrador.md` §3.1/§7.1, `comandos_jogador.md` § H |
| Como atualizar após sessão | `sistema/como_atualizar_arquivos.md` | Este arquivo |
| Horizontes da campanha (curto / médio / longo / fora) | `logs/context_pack_atual.md` bloco **NORTE** | `board/arco_ativo.md` (L1), `event_queue.md` (L2). **Não** copiar no board/dashboard |
| **Tier-0 / anti-esquecimento sandbox** | `logs/context_pack_atual.md` | `fatos_duros.md`, `vozes.md`, `comandos_jogador.md`, bloco **MOTOR** + **NORTE** + **AGENDA** + **META-ROTEIRO**. A regra fica; o nó é o cartão da cena. O freeze **não** entra aqui |
| Freeze do lugar deixado (não boot) | `logs/context_pack_pack.md` | Pack como ficou na saída de 05/08. O NOW vivo continua `context_pack_atual.md` |
| Boca / personalidade rápida | `sistema/vozes.md` | Boot e `[Refresh]`, a seguir ao pack e aos fatos duros. O querer do turno é o **Quer agora** de quem está no NOW, neste arquivo. Uma. Ficha e relacionamentos continuam a SoT longa e não se abrem para isto. O pack nomeia quem está na cena |
| Fatos que não se inventam | `sistema/fatos_duros.md` | context pack, board |
| Playbooks de comandos do jogador | `sistema/comandos_jogador.md` | instrucoes_projeto, diretrizes_ia |
| Micro-recursos / estoque / produtores | `economia.md` § Atores · Estoque · Ryan mínimo | `[Estoque]` playbook K; pack_badlands (só link) |
| **Abrir chat novo / handoff** | `sistema/novo_chat_procedimento.md` | `logs/handoff_atual.md`, `logs/context_pack_atual.md`, último `sessao_resumo_*.md` |
| Continuidade colável (estado vigente) | `logs/handoff_atual.md` | context pack, board |
| Simular mundo off-screen (pulso diário) | `sistema/pulso_procedimento.md` | `pulso_do_mundo/pack_badlands/pulso_geral.md`, pulsos NPC |
| Log de pulso (auditoria opcional) | `logs/pulso_YYYYMMDD.md` | [pulso_log_template.md](../logs/pulso_log_template.md) |
| **Regras RED (mecânica / testes)** | `sistema/regras_red/11_referencia.md` (atalho) | `00`–`10` full · Ruleset **1.4.0** · **não** tier-0 |
| Netrunning / Interface | `sistema/regras_red/10_netrunning.md` | ficha Alex, `07_roles` |
| Combate / ROF / stealth attack | `sistema/regras_red/02_combate.md` | `04_armas`, `03_ferimentos`, house |
| Armas (categorias) | `sistema/regras_red/04_armas.md` | **dano/ROF no loadout** |
| Cyberware / HL / jogada | `sistema/regras_red/05_cyberware.md` | ficha diz o que a pessoa tem; 05 diz número ou função |
| Skills (mapa STAT) | `sistema/regras_red/06_skills.md` | ficha |
| Role Abilities (crew) | `sistema/regras_red/07_roles.md` | fichas crew |
| Maker / craft / drones (regras) | `sistema/regras_red/08_techie.md` | ficha Ryan, `ryan_loadout`, economia |
| Veículos / perseguição / Mule (regras) | `sistema/regras_red/09_veiculos.md` | `fichas/vehicle - the_mule.md`, Valk |
| **Loadout tático Ryan (dano/ROF/WA)** | `fichas/ryan_loadout.md` | SoT stats de armas. Drone = uma linha; a spec mora na ficha |
| **Condor (envelope / lentes / trava)** | `fichas/drone - condor.md` | F16 · Pack · ave real reconstruída · não montaria |
| **Corujas (3 / recon noturno / infiltração)** | `fichas/drone - corujas.md` | F16 · Pack · ave real reconstruída · unmanned · sem módulo |
| **Pill (mula besouro-bola)** | `fichas/drone - pill.md` | F25 · médio · não é mochila · lugar da viagem no pack |
| **Warden (escorpião / mochila)** | `fichas/drone - warden.md` | F03 · não voa · a mochila é ele · ≠ Pill |
| **Vespas (Hornet, Vesper, Barbed)** | `fichas/drone - vespas.md` | F12 · pequenas · dano do taser não travado |
| HP / SP / Death Save | `sistema/regras_red/03_ferimentos.md` | ficha do personagem, Finalizar |
| House rules (stealth, drones, oficina) | `sistema/house_rules/regras_campanha.md` | `regras_red/00`, F03/F12/F16/F18/F25 |
| Versão do ruleset | `sistema/versionamento_regras.md` | `Ruleset: 1.4.0` no resumo novo; 017–028 ficam 1.3.0 |
| Planos de trabalho (sistema) | `plans/README.md` | `plans/add-cyberpunk-red-mechanics.md` |
| Auditoria combates pré-017 (só leitura) | `plans/auditoria_combates_canonicos.md` | F18 — **não** retcon |
| Agents OPSEC Ryan (Vault/Honeypot/…) | `plans/agent_security.md` | F19 · `ryan_loadout` · ≠ Warden drone |
| Brief de continuidade 035 (não cânone) | `plans/CONTEXTO E DIRETRIZES — CONTINUID.md` | Não é boot. O NOW vive no pack. Retrato da 034 |

**Padrão de resumos de sessão:** `logs/sessao_resumo_XXX.md` (ex.: `001` … `036`). Próximo número disponível: **037**.

---

## Estrutura Geral do Projeto

A tabela acima é o índice. Não há árvore de pastas neste arquivo. **2026-09-05:** Leopold / **Prometheus**. **2026-09-09:** Kaz — origem The Broker em `notas_narrador/kaz_broker_takahashi_background.md` (matching; vence “traído por corp” da ficha). **2026-09-12:** sessão **026** no índice. **2026-09-14:** fichas Condor e Corujas. **2026-09-28:** sessão **028**. **2026-10-14:** sessão **029**. **2026-10-14:** Pill, Warden e Vespas com ficha própria; `sistema/vozes.md`; freeze `logs/context_pack_pack.md` (não é boot). **2026-10-30:** sessão **030**. **2026-11-03:** sessão **032**. **2026-11-17:** sessão **033**. **2026-12-09:** sessão **034** (olaria concluída). **2026-12-20:** sessão **035** (residual alto, decisão de ficar mais uma semana para despedida). **2026-12-29:** sessão **036** (despedidas Sasha/Lira, intimidade tenda, esclarecimento porta NC). Próximo resumo: **037**. **2026-11-20:** ideias do Ryan em `logs/projetos_ryan.md` (E019 olaria). O downtime continua sendo só o que foi feito. Manual de criação na nota de saída. Canal reserva, casca do chip, crew e safehouse à espera em NC. Debrief feito. Destilaria com alívio. Olaria de cinco câmaras na oficina.

---

## Observações Gerais

- O `registro_arquivos.md` é o **arquivo de referência central**.
- **Resumos de Sessão:** Padrão `logs/sessao_resumo_XXX.md`. Próximo número: **037**.
- **Ruleset:** v1.4.0 em `sistema/regras_red/` (atual; 017–028 = 1.3.0; F18).
- O **Source of Truth** permanece nos arquivos do repo (`feature/linha-estavel`).
