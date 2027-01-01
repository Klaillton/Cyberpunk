# Fatos Duros (anti-alucinação)

**Finalidade:** lista **estável** de fatos que a IA **não pode inventar nem inverter**.  
**Uso:** tier-0 com `logs/context_pack_atual.md`; comando `[Verificar fato]`; boot/refresh.  
**Última revisão estrutural:** 14 de Outubro de 2026 (F25 — Pill; F03/F12 apontam para a ficha)

> Snapshot de **data/local/prioridade** vive no **context pack** (muda a cada sessão).  
> Este arquivo muda **raramente** — só quando a campanha redefinir um fato canônico.

---

## Hierarquia de verdade

1. Arquivos no repo branch **`feature/linha-estavel`** (local após sync ou **RAW**)
2. Snapshot em `logs/context_pack_atual.md` / `board/board_campanha.md`
3. Memória de chat / share Grok → **nunca** vence conflito

**RAW base:**  
`https://raw.githubusercontent.com/Klaillton/Cyberpunk/feature/linha-estavel/`

---

## F10 — Conhecimento do personagem

Cada personagem só age, fala ou reage com o que efetivamente conhece. Vale para todo NPC, em toda cena, mesmo quando o narrador já sabe os acontecimentos.

1. **Experiência.** Um personagem não conhece automaticamente cenas anteriores de que não participou. Não conhece conversa privada, gesto, expressão, decisão ou acontecimento que não presenciou ou de que não foi informado. Não lhe atribuas uma interação só porque ela foi narrada antes. A narração de uma cena não dá o conteúdo dela a quem não estava.
2. **Inferência.** Pode suspeitar, interpretar ou deduzir a partir do que tem. Isso sai como suspeita ou interpretação, nunca como fato conhecido. Inferência do narrador não vira conhecimento do NPC. Onisciência do narrador não gera fala, pergunta nem reação que dependa de informação inacessível ao personagem.
3. **Antes da fala.** O que este personagem presenciou? O que alguém lhe contou? O que pode legitimamente deduzir? O que não tem como saber? Se a informação não está disponível para ele, não se usa.

---

## Fatos estáveis (campanha inteira)

| ID | Fato | Onde confirmar |
| -- | ---- | -------------- |
| **F01** | Branch canônica da rota normal: `feature/linha-estavel` | `instrucoes_projeto.md` |
| **F02** | Source of truth = arquivos do repo. Memória de chat **não** é canon | `diretrizes_ia.md` |
| **F03** | **Warden** = drone **terrestre** scorpion-like (modo mochila/transporte). **Não voa**. A mochila nas costas é ele. **≠ Pill** (F25). **≠** Arbiter/Watchdog (F19). Spec: [drone - warden.md](../fichas/drone%20-%20warden.md) | ficha Warden |
| **F04** | **Stitch** = Dr. Stephania Voss (MedTech da **crew**). **Doc** = Elisa “Doc” Moreau (passado de Ryan). Nunca trocar os nomes | [Stitch](../fichas/medtech%20-%20stephania_stitch_voss.md) · [Doc](../fichas/npc/elisa_doc_moreau.md) |
| **F05** | Ryan e Stephania compartilham sobrenome **Voss** por coincidência — **sem parentesco** | Ficha Stitch / ryan_relacionamentos |
| **F06** | Protagonista jogável: **Ryan “Wireghost” Voss** (Techie). Valkirya, Alex, Reina, Kaz, Stitch, **Jax “Razor” Kane**, **Emilia “Echo” Rivera** (Media), **Leopold von und zu Habsbrück** (Rockerboy) = **crew** (NC) | mapa_relacional |
| **F14** | **Scout** = sentinela/recon do Pack Badlands (apelido; scavs). **≠** Jax **“Razor” Kane** (Solo crew). Razor **não** está nas Badlands | [scout.md](../fichas/npc/scout.md) |
| **F20** | **Sparrow** = **Lina “Sparrow” Park** (contato/fixer, **pessoa**). **Steel** = **Marcus “Steel” Rivera** (contato, **pessoa**). Handles de rádio **≠** sistema/drone/protocolo. Steel **≠** Emilia “Echo” **Rivera** | [lina_park](../fichas/npc/lina_park.md) · [marcus_steel_rivera](../fichas/npc/marcus_steel_rivera.md) |
| **F07** | Ryan × Valkirya = relação **consolidada** (amor declarado); ela costuma escolher roupa em saídas | ryan / lena relacionamentos; guarda-roupa |
| **F08** | **The Mule** = veículo dela; equipe operacional **Valk + Mule** (atalho de mesa) | vehicle - the_mule; ficha |
| **F21** | Handle de rua = **Valkirya**. Nome civil: Lena Kane. **Valk** e **Morena** = apelidos **carinhosos do Ryan** (os dois; **Morena** é a forma usual no carinho). Outros (Pack, crew, jobs, Echo) usam **Valkirya** ou Lena, não “Valk” nem “Morena”, salvo se tiverem pego o apelido dele. “Morena” na boca do Ryan é ela — não é NPC nova. **Sem retcon** de logs/diálogos já gravados | ficha nomad · este arquivo |
| **F22** | Mentor/companheiro NET de **Alex “Specter” Kane** = **Janus** (nunca “Handler”). Natureza e fragmentos = só a [nota do narrador](../fichas/notas_narrador/alex_specter_kane_background_consolidado.md). Ryan, Pack e Valkirya **não** sabem que Janus é IA. Não narrar Janus em cena do Pack. Não usar Janus como segundo PC / Interface extra. Interface dela = **6** (3 NET Actions) | ficha Alex · nota |
| **F23** | **Leopold von und zu Habsbrück** = Rockerboy da crew (NC, off-screen). Handle = **Prometheus**. Chama ≠ brasão. Slogan = **O FOGO NÃO É DELES.** Tese: *a cidade pertence a quem vive nela*. Líder Zoner **sem nome**. Ele ainda **usa o sobrenome às escondidas** (vergonha; não é trunfo de mesa). Espartana vs caveira = [echo_exposicao](echo_exposicao.md) §7.1. CI **6**. Não narrar no Pack | ficha rockerboy · nota |
| **F24** | **Uncredited** = nome de **saída** (pista, salão, after). Leo + Echo batizaram. ≠ **Void List** (job / vazamento). ≠ “crew do Kaz”. ≠ **Prometheus** (ele). Não usar no feed de op. Crew faz WTF e segue se tiver bebida. Off-screen até NC | crew_relacionamentos · echo_exposicao |
| **F25** | **Pill** = drone **médio**, mula besouro-bola, equipamento externo, sem Humanity. Carrega carga. Anda com o Ryan ou espera fechado. Fecha o corpo e vira uma bola para proteger o que está dentro. **Não é item de mochila. Não cabe em mochila.** A mochila é o Warden (F03). HP/SP e dano da fuga **não** travados. O lugar desta viagem mora no context pack, não aqui. Spec: [drone - pill.md](../fichas/drone%20-%20pill.md) | ficha Pill · loadout |
| **F09** | Job 001 (extração Vossler / Biotechnica) e incursões Raffen são **passados registrados** em `logs/` — não reinventar o outcome | job_001, incidentes, sessões |
| **F10** | Cada personagem só age, fala ou reage com o que conhece. Cena narrada não é conhecimento de quem não estava. Suspeita não é fato. Seção **F10** acima | este arquivo |
| **F11** | Casas modulares dobráveis = projeto de Ryan. Conhecem: Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes. O restante do Pack não foi informado. Sem aprovação de produção em escala, sem equipe de produção ativa e sem casas entregues (E012 em andamento; E014 = resposta de Reyes nesse grupo) | board / event_queue E012·E014 |
| **F17** | **Doc** = Dra. Elisa Moreau ([npc/elisa_doc_moreau.md](../fichas/npc/elisa_doc_moreau.md)); visita **E011** pendente em NC | ficha Doc · E015 checklist |
| **F12** | Vespas de combate/recon: **Hornet, Vesper, Barbed**. Pequenas. Marcha com o Ryan. **Não** são mochila, **não** são o Pill, **não** são Condor/Corujas. Dano do taser e do explosivo pequeno **não** travado. Spec: [drone - vespas.md](../fichas/drone%20-%20vespas.md) | ficha Vespas |
| **F16** | **Condor** + **Corujas** = drones miméticos de Ryan, **operacionais** no Pack (demo 20/07). Construção = **pele/plumagem de ave real** (E013) + mecânica interna — quem olha vê a ave, **não** um drone pintado. Condor = **unmanned** (gancho/visor; payload = módulo); recon **longe / movimento**. Corujas = **3** unidades, unmanned, sem módulo; recon **perto / informação**, voo silencioso / noite. Specs: [drone - condor.md](../fichas/drone%20-%20condor.md) · [drone - corujas.md](../fichas/drone%20-%20corujas.md). Não confundir com Vespas. Enxame mini-drones = só ideia (21/07) | fichas drones · loadout · sessão 012 |
| **F13** | Próximo número de resumo de sessão: ver `registro_arquivos.md` (não inventar o NNN) | registro_arquivos |
| **F15** | Valkirya **não** se refere a Ryan como **“herói”** / **“herói solitário”** (promessa pós-episódio **14/07/2026** na oficina/depósito). Preocupação = outras palavras. Gatilho ativo; memória **não** desbloqueada | [ryan_gatilhos_memorias.md](../fichas/notas_narrador/ryan_gatilhos_memorias.md) · relacionamentos |
| **F18** | **Ruleset** atual **v1.4.0** ([versionamento_regras.md](versionamento_regras.md)): chrome na jogada é número ou função ([05](regras_red/05_cyberware.md)). Sessões **017–028** ficam em **1.3.0**, sem retcon. **001–016** = pré-camada. Stats Ryan: [ryan_loadout.md](../fichas/ryan_loadout.md). NET: [10_netrunning.md](regras_red/10_netrunning.md). | regras_red · loadout |
| **F19** | **Agents WIREGHOST:** **Vault** (chip **implantado**, air-gap, **corte em qualquer anomalia**, wipeout se captura; L3–L4) · **Profissional** (stick **subdermal**, ops, **dummy** se suspeita) · **Honeypot** (Agent **visível** = cobertura + isca L0; sem Pack/L3 real) · **Arbiter** + **Watchdog** (política e trajetória). Soft-canon pós-Arasaka; SoT 2026-08-08. **Arbiter ≠** drone **Warden** (**F03**). Spec: [plans/agent_security.md](../plans/agent_security.md) | agent_security · loadout |

---

## Fatos de contexto local (preencher / invalidar via board)

Estes **não** são eternos. Se o `board` disser outra região, **ignorar** a linha desatualizada e confiar no board + context pack NOW.

| ID | Enquanto válido | Fato |
| -- | --------------- | ---- |
| **L01** | Ryan hospedado no Pack Badlands | Reyes = líder; Tio Gringo = forja; acampamento = base atual |
| **L02** | Downtime Pack (pós-011) | E010 concluída 10/07; protótipo externo daquele período. Node aprovado em 03/07; filtragem e biodigestor não confirmados como instalados ou testados |
| **L03** | Segredo casas | O grupo de F11 conhece o projeto. O restante do Pack não foi informado. E014 não é produção aprovada nem anúncio público (F11 / E012) |

Quando Ryan for a **Night City** ou outra região: atualizar context pack NOW; marcar L0x como N/A no pack; não carregar pulso Pack por default.

---

## Proibições rápidas (atalho)

- Não fazer Warden voar ou “flutuar como drone aéreo” como regra padrão. A mochila nas costas é o **Warden** (**F03**).
- Não guardar o **Pill** dentro de mochila nem narrar o Pill como item de bolsa. Pill = mula besouro-bola, médio (**F25**). Spec: [drone - pill.md](../fichas/drone%20-%20pill.md).
- Não narrar Condor/Corujas como drone pintado / casco com adesivo de penas. São **aves reais reconstruídas** (**F16**). Ver a ave **não** quebra o mimetismo. Não inventar espécie, envelope km das Corujas, nem HP/SP/MOVE do Condor.
- Não chamar Stephania de “Doc” nem Elisa de “Stitch”.
- Não revelar casas modulares ao pack “porque é óbvio”.
- Não usar data de chat Grok (ex. 24/06) se o **board** diz julho/2026.
- Não criar NPC/facção/local já listado em `registro_arquivos` / mapa.
- Não colocar **Jax “Razor” Kane** (crew) nas Badlands em scav/incursão — usar **Scout** ([scout.md](../fichas/npc/scout.md)).
- Não tratar Jax como vendetta anti-Militech nem como tema de cyberpsychosis. Off-screen até NC / job conjunto.
- Não narrar **Sparrow** / **Steel** como software, modo Agent ou tipo de sinal — são **NPCs** (**F20**).
- Não despejar backstory da **Echo** (acidente, Correção Editorial, Chamber, flerte) numa cena do Pack. Off-screen até reencontro NC. ≠ Steel Rivera.
- Não narrar **Leopold / Prometheus** no Pack. Não despejar teia Habsbrück / avó / job do Kaz / semanas Zoners / grafite na cerca. Handle = **Prometheus**. Slogan = **O FOGO NÃO É DELES.** Tese da causa = *a cidade pertence a quem vive nela*. Líder Zoner **sem nome**. Sobrenome às escondidas = vergonha, não trunfo. Espartana ≠ caveira. ≠ Voodoo Boys (**F23**).
- Não usar **Uncredited** em vazamento / Void List / job. Nome de **saída** só. Não anunciar a crew como Void List numa festa (**F24**).
- Não fazer Valkirya chamar Ryan de **“herói”** / **“herói solitário”** (bordão ou “combinado?”) — promessa 14/07; gatilho que dói (**F15**). Usar *não vai sozinho*, *planeja comigo*, *leva o time*.
- Não reabrir Valkirya no boot como briefing/CO se o pack diz residual íntimo. Acordo 019 = **perguntar** uma vez antes de vetar; idle relacional ≠ “Valk cobra o plano”.
- Não tratar **Valk** nem **Morena** como handle de rua. Handle = **Valkirya**. Os dois são só do Ryan (carinho); **Morena** é a forma usual. “Morena” na boca dele é a Lena — não é outra pessoa. Outros não usam, salvo quem tenha pego o apelido (**F21**). Logs antigos **não** reescrever.
- Não chamar o mentor de Alex de **Handler**. Não revelar que **Janus** é IA em cena do Pack. Não rolar Janus no lugar dela (**F22**).
- Não re-rolar nem “corrigir” outcomes das sessões **001–016** com a camada mecânica (**F18**). Ver [auditoria_combates_canonicos.md](../plans/auditoria_combates_canonicos.md) (só observação).
- Sob risco/oposição (sessão **017+**): não narrar sucesso automático; usar [regras_red](regras_red/00_integridade_regras.md) · atalho [11_referencia](regras_red/11_referencia.md).
- Não confundir **Arbiter** / **Watchdog** (Agents) com **Warden** drone (**F03** / **F19**).
- Não colocar dados reais do Pack / L3–L4 no Honeypot; Vault **sem** rede em idle; **anomalia no Vault = corte** (sem “duelo NET” no cofre).
- Sync Vault: **não** direto do Profissional; terceira interface (Neural one-shot) após validação — ver spec.

---

## Referências

- [Context pack atual](../logs/context_pack_atual.md) · [Comandos do jogador](comandos_jogador.md)
- [Instruções](instrucoes_projeto.md) · [Diretrizes IA](diretrizes_ia.md) · [Board](../board/board_campanha.md)
- [Regras RED](regras_red/00_integridade_regras.md) · [House rules](house_rules/regras_campanha.md) · [Versionamento](versionamento_regras.md)
