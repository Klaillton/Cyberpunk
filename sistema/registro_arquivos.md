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

```text
cyberpunk/
├── README.md
├── reputacao.md
├── heat.md
├── event_queue.md
├── economia.md
├── base/                          ← PDFs de referência. Não é boot
│   ├── Cyberpunk Red.pdf
│   ├── Night City 2045 Atlas Full.pdf
│   └── RTG-CPR-*.pdf              ← DLC
├── board/
│   ├── board_campanha.md          ← Board oficial (estado narrativo)
│   ├── arco_ativo.md              ← L1 e off-screen
│   └── campanha_referencia.md     ← Snapshot histórico
├── campanha/                      ← orientação de arco. Não é boot. O pack ganha a cena
│   ├── plano_diretor.md
│   ├── cronologia_campanha.md
│   ├── arcos/
│   │   ├── arco_principal.md
│   │   ├── arcos_secundarios.md
│   │   └── arcos_encerrados.md
│   └── faccoes/
│       ├── raffen_shiv.md         ← dossiê narrativo. Não é a ficha em facoes/
│       └── biotechnica_dossie.md
├── consequencias/
│   └── consequencias_persistentes.md
├── facoes/
│   ├── faccao_template.md
│   ├── pack_badlands.md
│   └── faccoes_geral.md
├── fichas/
│   ├── techie - ryan_wireghost_voss.md
│   ├── nomad - lena_valk_kane.md
│   ├── netrunner - alex_specter_kane.md
│   ├── solo - reina_bearclaw_morales.md
│   ├── solo - jax_razor_kane.md
│   ├── medtech - stephania_stitch_voss.md
│   ├── fixer - kaz_the_broker_takahashi.md
│   ├── media - emilia_echo_rivera.md
│   ├── rockerboy - leopold_habsbruck.md
│   ├── vehicle - the_mule.md
│   ├── drone - condor.md
│   ├── drone - corujas.md
│   ├── drone - pill.md
│   ├── drone - warden.md
│   ├── drone - vespas.md
│   ├── ryan_loadout.md
│   ├── ryan_guarda_roupas.md
│   ├── crew_guarda_roupas.md
│   ├── reina_armour_project.md    ← não canônico até ATIVO
│   ├── reina_byke_project.md      ← não canônico até ATIVO
│   ├── npc/
│   │   ├── npc_template.md
│   │   ├── reyes.md
│   │   ├── tio_gringo.md
│   │   ├── rusty.md
│   │   ├── scout.md
│   │   ├── sasha.md
│   │   ├── lira.md
│   │   ├── lina_park.md
│   │   ├── marcus_steel_rivera.md
│   │   ├── nia_brooks.md
│   │   ├── elisa_doc_moreau.md
│   │   ├── dr_elias_vossler.md
│   │   ├── mara_recruit.md
│   │   ├── elias_recruit.md
│   │   └── tomas_recruit.md
│   ├── notas_narrador/
│   │   ├── ryan_background_completo.md
│   │   ├── ryan_gatilhos_memorias.md
│   │   ├── ryan_veiculos_relacoes.md
│   │   ├── ryan_valor_pack.md
│   │   ├── lena_valkyria_kane_background.md
│   │   ├── alex_specter_kane_background_consolidado.md
│   │   ├── alex_specter_kane_backstory.md
│   │   ├── reina_bearclaw_morales_background.md
│   │   ├── emilia_echo_rivera_background.md
│   │   ├── jax_razor_kane_background.md
│   │   ├── leopold_habsbruck_background.md
│   │   ├── kaz_broker_takahashi_background.md
│   │   ├── stephania_stitch_background.md
│   │   ├── safehouse_planta_futura.md
│   │   ├── crew_vestindo_agora.md
│   │   └── roupa_por_ocasiao.md
│   ├── old_files/                 ← não consultar
│   └── _backup_pre_cpr/           ← não consultar
├── imagens/                       ← retratos e referências. crew/ e ryan/ são pastas
├── ideas_concepts/                ← soft-canon. Não é boot
├── plans/                         ← trabalho de sistema. Não é boot
├── pulso_do_mundo/
│   ├── README.md
│   ├── template_pulso_npc.md
│   ├── pack_badlands/
│   │   ├── pulso_geral.md
│   │   ├── badlands_node.md       ← E007. Aprovação não é componente instalado
│   │   ├── reyes.md
│   │   ├── tio_gringo.md
│   │   ├── sasha_e_lira.md
│   │   ├── scout.md
│   │   ├── criancas.md
│   │   └── recrutas.md
│   └── crew/
│       ├── valk.md
│       ├── kaz.md
│       ├── alex.md
│       ├── reina.md
│       ├── stephania_stitch.md
│       ├── jax.md
│       ├── echo.md
│       └── leopold.md
├── logs/
│   ├── context_pack_atual.md      ← tier-0. NOW vivo
│   ├── context_pack_template.md
│   ├── context_pack_pack.md       ← freeze 05/08. Não é boot
│   ├── handoff_atual.md
│   ├── handoff_template.md
│   ├── downtime_ryan.md
│   ├── projetos_ryan.md
│   ├── notas_sessao.md            ← rascunho. Não é cânone
│   ├── job_template.md
│   ├── job_001_extracao_vossler.md
│   ├── incidente_001_incursao_recursos_raffen.md
│   ├── incidente_002_incursao_noturna_raffen.md
│   ├── pulso_log_template.md
│   ├── pulso_20260703.md
│   ├── pulso_20260802.md … pulso_20260805.md
│   ├── sessao_resumo_template.md
│   ├── sessao_resumo_001.md … sessao_resumo_036.md
│   └── chats/                     ← arquivo. Não é cânone. Não é boot
│       ├── README.md
│       └── sessao_*.md
├── relacionamentos/
│   ├── mapa_relacional_geral.md   ← Hub de personagens
│   ├── ryan_relacionamentos.md
│   ├── crew_relacionamentos.md
│   ├── crew_polycule_ryan_valk_alex_reina.md
│   ├── faccao_relacionamentos.md
│   ├── alex_specter_kane_relacionamentos.md
│   ├── lena_valk_kane_relacionamentos.md
│   ├── reina_bearclaw_morales_relacionamentos.md
│   └── leopold_habsbruck_relacionamentos.md
├── scripts/
│   ├── exportar_chat.py
│   ├── sync_campanha.py
│   └── verificar_consistencia.py
└── sistema/
    ├── registro_arquivos.md       ← Este arquivo
    ├── instrucoes_projeto.md
    ├── diretrizes_ia.md
    ├── diretrizes_narrador.md
    ├── vozes.md                   ← boca. Quer agora de quem está no NOW
    ├── fatos_duros.md
    ├── comandos_jogador.md
    ├── motor_cena_1pager.md
    ├── npc_agencia_cena.md
    ├── novo_chat_procedimento.md
    ├── como_atualizar_arquivos.md
    ├── dashboard_contexto.md
    ├── pulso_procedimento.md
    ├── cena_ambientacao_ganchos.md
    ├── set_lugares.md
    ├── roteiro_pendencias.md
    ├── echo_exposicao.md
    ├── versionamento_regras.md
    ├── regras_red/                ← 00–11. Atalho: 11_referencia.md. Não é tier-0
    └── house_rules/
        └── regras_campanha.md
```

---

## Arquivos de Estado do Mundo

| Arquivo | Status | Finalidade | Consultar junto com |
| ------- | ------ | ---------- | ------------------- |
| `logs/context_pack_atual.md` | Ativo | NOW, NORTE, AGENDA, MOTOR | `fatos_duros.md`, `vozes.md`, `handoff_atual.md` |
| `logs/handoff_atual.md` | Ativo | Continuidade colável | context pack, último resumo |
| `board/board_campanha.md` | Ativo | Estado narrativo atual | `dashboard_contexto.md`, `consequencias_persistentes.md` |
| `board/arco_ativo.md` | Ativo | Arco em foco e off-screen | pack (NORTE), `event_queue.md` |
| `sistema/fatos_duros.md` | Ativo | Fatos que não se inventam | context pack, board |
| `sistema/vozes.md` | Ativo | Boca. O Quer agora de quem está no NOW | context pack. Ficha e relacionamento não se abrem para o turno |
| `reputacao.md` | Ativo | Reputação por facção e NPC | `faccao_relacionamentos.md`, `facoes/` |
| `heat.md` | Ativo | Nível de exposição e perseguição | `event_queue.md`, `echo_exposicao.md` |
| `event_queue.md` | Ativo | Fila de eventos globais pendentes | board, arco, `heat.md` |
| `economia.md` | Ativo | Estado financeiro e estoque | board, `downtime_ryan.md` |
| `consequencias/consequencias_persistentes.md` | Ativo | Impactos permanentes | board, `logs/sessao_resumo_*.md` |

---

## Arquivos Auxiliares e de Sistema

| Arquivo | Status | Finalidade | Consultar junto com |
| ------- | ------ | ---------- | ------------------- |
| `sistema/dashboard_contexto.md` | Ativo | Resumo rápido para a IA | Arquivos de estado. Não substitui o pack |
| `relacionamentos/mapa_relacional_geral.md` | Ativo | Hub de personagens e relações | `fichas/`, `relacionamentos/` |
| `sistema/instrucoes_projeto.md` | Ativo | Instruções do projeto | `diretrizes_ia.md`, este arquivo |
| `sistema/diretrizes_ia.md` | Ativo | Boot e regras da IA | `instrucoes_projeto.md`, este arquivo |
| `sistema/diretrizes_narrador.md` | Ativo | Regras de narração | `diretrizes_ia.md`, motor §7.1 |
| `sistema/comandos_jogador.md` | Ativo | Playbooks dos comandos | `instrucoes_projeto.md` |
| `sistema/motor_cena_1pager.md` | Ativo | Motor anti-eco | bloco MOTOR do pack |
| `sistema/npc_agencia_cena.md` | Ativo | NPCs agem entre si | `comandos_jogador.md` § H |
| `sistema/novo_chat_procedimento.md` | Ativo | Abrir chat novo | `handoff_atual.md` |
| `sistema/como_atualizar_arquivos.md` | Ativo | Manutenção pós-sessão | Este arquivo |
| `sistema/pulso_procedimento.md` | Ativo | Mundo off-screen, 1× por dia | `pulso_do_mundo/` |
| `README.md` | Ativo | Visão geral e entrada | Este arquivo |

---

## Observações Gerais

- O `registro_arquivos.md` é o **arquivo de referência central**.
- Os arquivos mais críticos para manter atualizados são:
  - `logs/context_pack_atual.md`
  - `logs/handoff_atual.md`
  - `board/board_campanha.md`
  - `consequencias/consequencias_persistentes.md`
  - `relacionamentos/ryan_relacionamentos.md`
  - `sistema/dashboard_contexto.md`
  - `relacionamentos/mapa_relacional_geral.md`
  - `sistema/vozes.md` (o Quer agora, quando o querer da pessoa muda)
- **Resumos de Sessão:** Padrão `logs/sessao_resumo_XXX.md`. Próximo número: **037**.
- **Conversas:** `logs/chats/` é arquivo. Não é cânone e não entra no boot.
- **Jobs / Gigs:** Padrão `logs/job_XXX_<slug>.md`. Sessões referenciam o job; não duplicar táticas completas no resumo.
- **NPCs secundários:** Um arquivo em `fichas/npc/<slug>.md`. Índice em [mapa_relacional_geral.md](../relacionamentos/mapa_relacional_geral.md). Não misturar vários NPCs num único arquivo.
- **Facções:** Detalhes em `facoes/`. Facções menores em `facoes/faccoes_geral.md`. O dossiê Raffen em `campanha/faccoes/raffen_shiv.md` não substitui essa ficha.
- **Campanha:** `campanha/` orienta arco e relógio. Não entra no boot. Não ganha ao context pack, aos fatos duros nem à fila.
- **Ruleset:** v1.4.0 em `sistema/regras_red/` (017–028 ficam em 1.3.0). Não é tier-0.
- **Referências cruzadas:** Cada arquivo relevante possui seção `## Referências` apontando para arquivos relacionados.
- O **Source of Truth** permanece nos arquivos do repo (`feature/linha-estavel`).

---

## Referências

- [README.md](../README.md)
- [Instruções do Projeto](instrucoes_projeto.md) · [Diretrizes IA](diretrizes_ia.md) · [Diretrizes Narrador](diretrizes_narrador.md) · [Como Atualizar](como_atualizar_arquivos.md)
- [Vozes](vozes.md) · [Fatos duros](fatos_duros.md) · [Motor](motor_cena_1pager.md) · [Comandos](comandos_jogador.md)
- [Dashboard de Contexto](dashboard_contexto.md) · [Board](../board/board_campanha.md) · [Pack](../logs/context_pack_atual.md) · [Handoff](../logs/handoff_atual.md)
- [Mapa Relacional Geral](../relacionamentos/mapa_relacional_geral.md)
