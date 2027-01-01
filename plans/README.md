# Planos de trabalho (`plans/`)

**Finalidade:** controlar **o que estamos construindo** (sistema, processo, mecânica, tooling) — **não** o estado narrativo da campanha.

| Tipo de arquivo | Onde mora |
| --------------- | --------- |
| Planos de trabalho / features | **`plans/`** (esta pasta) |
| Estado da campanha (NOW, board, resumos) | `board/`, `logs/`, `event_queue.md`, etc. |
| Regras de jogo (após implementação) | `sistema/regras_red/`, `sistema/house_rules/` |

---

## Convenção

| Campo | Regra |
| ----- | ----- |
| Nome do arquivo | `kebab-case.md` (ex.: `add-cyberpunk-red-mechanics.md`) |
| Idioma no nome | português ou inglês, mas **consistente** e sem typos |
| Status (no topo do plano) | `draft` · `approved` · `in_progress` · `done` · `cancelled` |
| Conteúdo mínimo | objetivo · escopo · não-escopo · fases · arquivos tocados · critérios de sucesso · dependências |
| Atualização | ao mudar de fase, atualizar `status` e data |

### Template rápido

```markdown
# Título

**Status:** draft  
**Atualizado:** YYYY-MM-DD  
**Objetivo:** …

## Escopo / Não-escopo
## Fases
## Arquivos
## Critérios de sucesso
## Dependências
```

---

## Índice

| Plano | Status | Resumo |
| ----- | ------ | ------ |
| [add-cyberpunk-red-mechanics.md](add-cyberpunk-red-mechanics.md) | `done` (fases 0–5) | Ruleset **v1.3.0** neste plano. O ruleset vivo da mesa é **v1.4.0** em `sistema/regras_red/` |
| [auditoria_combates_canonicos.md](auditoria_combates_canonicos.md) | `done` | Observação I001/I002/J001/T008… · **sem retcon** |
| [alex_specter_kane_vida_pessoal.md](alex_specter_kane_vida_pessoal.md) | `done` (folded 2026-10-22) | Vida em NC da Alex. SoT na ficha e na nota §D |
| [stitch_vida_pessoal_dinamica_crew.md](stitch_vida_pessoal_dinamica_crew.md) | `done` (folded 2026-10-22) | Vida, casa, Vlad/Darius e contatos da Stitch. SoT na ficha e na nota §7–10 |
| [echo_vida_pessoal_relacoes.md](echo_vida_pessoal_relacoes.md) | `done` (folded 2026-10-22) | Vida em NC da Echo. SoT na ficha e na nota §D |
| [nia_brooks.md](nia_brooks.md) | `done` (folded 2026-10-22) | Nia Brooks, amiga do círculo da Alex. SoT em `fichas/npc/nia_brooks.md` |
| [ryan_relacoes_veiculos_patrimonio.md](ryan_relacoes_veiculos_patrimonio.md) | `done` (folded 2026-10-23) | Depósito 6+4, ex e patrimônio do Ryan. SoT na ficha e na nota de narrador. Valk não sabe |
| [Notas_extras_safehouse_e_dinamicas.md](Notas_extras_safehouse_e_dinamicas.md) | `done` (folded 2026-10-23) | Planta futura da safehouse. Não é SET NOW. SoT em `fichas/notas_narrador/safehouse_planta_futura.md` |
| [Leopold_Habsbruck_consolidado.md](Leopold_Habsbruck_consolidado.md) | `done` (folded 2026-10-23) | Delta novo: Tomas Rhee, Mara Velez, Silas Vane, caos como tipo, cliente de Kaz sem nome. SoT na ficha e na nota §D |
| [add_reina_armor_energy_shield.md](add_reina_armor_energy_shield.md) | `done` (folded 2026-10-30) | Escudo do Estágio 2. SoT em `fichas/reina_armour_project.md`. Projeto continua não canônico |
| [agent_security.md](agent_security.md) | `active` (2026-08-08) | Agents: implant Vault · subdermal Prof · Honeypot visível · Arbiter/Watchdog · F19 |
| [olaria_integrada_pack.md](olaria_integrada_pack.md) | `done` (folded 2026-11-20) | Olaria do Pack (E019), versão simplificada. SoT em `logs/projetos_ryan.md` |
| [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md) | `in_progress` | Controle da cópia local na seção 13. Não está confirmado nem no GitHub |
| ~~add_cyberpunk_mecanichs.md~~ | `cancelled` | Typo + conteúdo superado — ver link no arquivo |

---

## Auditoria narrativa

Estes nomes são staging. Não são estado e não se copiam por cima do oficial. O que a cópia local alterou, o que ficou de fora e o que ninguém confirmou está na seção 13 de [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md). Enquanto não houver commit, o GitHub não tem essa seção.

`arco_ativo_patch.md`, `badlands_node.md`, `board_campanha_patch.md`, `consequencias_persistentes_patch.md`, `context_pack_atual_patch.md`, `economia_braco_reaper_patch.md`, `event_queue.md`, `faccao_relacionamentos.md`, `guia_integracao_atualizado.md`, `handoff_atual_patch.md`, `heat.md`, `pack_badlands_faccao.md`, `projetos_ryan.md`, `pulso_geral_pack_badlands.md`, `recrutas_pack_badlands.md`, `registro_arquivos_patch.md`, `relatorio_auditoria_cyberpunk_red_linha_estavel.md`, `reputacao.md`, `set_lugares_patch_v2.md`.

`set_lugares_patch.md` sem sufixo não está na pasta. Nada desta lista foi apagado.

## Fluxo

```text
draft em plans/  →  revisão  →  approved  →  in_progress  →  implementação  →  done
```

Plan mode do Grok (`sessions/.../plan.md`) é rascunho de sessão; **plano canônico de trabalho** = arquivo em `plans/` após aprovação.
