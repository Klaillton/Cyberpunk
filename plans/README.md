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
| [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md) | `in_progress` | Guia e controle. Inventário: 37 nomes no commit. Não está confirmado |
| ~~add_cyberpunk_mecanichs.md~~ | `cancelled` | Typo + conteúdo superado — ver link no arquivo |

---

## Auditoria narrativa

Passo 7 do guia. Cada nome de `plans/` fica classificado. Nada se apaga. Staging não se copia por cima do oficial. O registo do que já entrou na linha estável está na seção 13 de [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md). Não está confirmado.

| Arquivo | Classe | O que fazer |
| --- | --- | --- |
| [arco_ativo_patch.md](arco_ativo_patch.md) | staging | Já entrou em `board/arco_ativo.md` por trechos. Não copiar. |
| [badlands_node.md](badlands_node.md) | staging | Oficial em `pulso_do_mundo/pack_badlands/badlands_node.md`, com a §3 corrigida. Não copiar esta versão. |
| [board_campanha_patch.md](board_campanha_patch.md) | staging | Já entrou em `board/board_campanha.md` por trechos. Não copiar. |
| [consequencias_persistentes_patch.md](consequencias_persistentes_patch.md) | staging | Já entrou por acréscimo. Não copiar. |
| [context_pack_atual_patch.md](context_pack_atual_patch.md) | staging | Trechos no pack. MOTOR e Boca ficaram. Não copiar. |
| [economia_braco_reaper_patch.md](economia_braco_reaper_patch.md) | staging | P008 veio do resumo 012, não da sessão 011 deste patch. Não copiar. |
| [event_queue.md](event_queue.md) | staging | O oficial foi corrigido à mão. Este preparado ainda tem frase errada de E008. Não copiar. |
| [faccao_relacionamentos.md](faccao_relacionamentos.md) | staging | Oficial atualizado sem colar este arquivo. Não copiar. |
| [guia_integracao_atualizado.md](guia_integracao_atualizado.md) | obsoleto | Conta 45 e ainda fala em primeiro ciclo. Não usar. |
| [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md) | guia | Seções 11 e 12 mandam. Seção 13 regista. Não está confirmado. |
| [handoff_atual_patch.md](handoff_atual_patch.md) | staging | Cutter e destilaria já estão no handoff. Não copiar. P008 não entra no prompt. |
| [heat.md](heat.md) | staging | Heat Global continua Média no oficial. Não copiar. |
| [pack_badlands_faccao.md](pack_badlands_faccao.md) | staging | Ainda afirma produção aprovada. Não copiar. |
| [projetos_ryan.md](projetos_ryan.md) | staging | Oficial corrigido à mão. Não copiar. |
| [pulso_geral_pack_badlands.md](pulso_geral_pack_badlands.md) | staging | Não está pronto. O destino continua `pulso_geral.md`. Não copiar. |
| [recrutas_pack_badlands.md](recrutas_pack_badlands.md) | staging | O nome `recrutas.md` ficou. Não copiar. |
| [registro_arquivos_patch.md](registro_arquivos_patch.md) | staging | Só entraram os caminhos novos na árvore. Não aplicar o patch inteiro. |
| [relatorio_auditoria_cyberpunk_red_linha_estavel.md](relatorio_auditoria_cyberpunk_red_linha_estavel.md) | referência | Fora desta integração. O P0 de regras já está na linha desde o PR #35. |
| [reputacao.md](reputacao.md) | staging | Números oficiais intactos. Não copiar. |
| [set_lugares_patch_v2.md](set_lugares_patch_v2.md) | staging | Cartões e três linhas já entraram. Não substituir a tabela inteira. |
| [add-cyberpunk-red-mechanics.md](add-cyberpunk-red-mechanics.md) | folded | Ruleset vivo é 1.4.0. Não integrar de novo. |
| [add_cyberpunk_mecanichs.md](add_cyberpunk_mecanichs.md) | cancelled | Typo. Não usar. |
| [add_reina_armor_energy_shield.md](add_reina_armor_energy_shield.md) | folded | SoT na ficha do projeto. Não integrar de novo. |
| `adds_lena_.md` | ausente | Está no `.gitignore`. Não está no commit. Não criar o arquivo. |
| [adds_reina.md](adds_reina.md) | folded | Já foi partido para a ficha. Não integrar de novo. |
| [agent_security.md](agent_security.md) | active | Fonte de F19. Fora desta integração narrativa. |
| [alex_specter_kane_vida_pessoal.md](alex_specter_kane_vida_pessoal.md) | folded | SoT na ficha. Não integrar de novo. |
| [auditoria_combates_canonicos.md](auditoria_combates_canonicos.md) | done | Sem retcon. Não integrar de novo. |
| [CONTEXTO E DIRETRIZES — CONTINUID.md](CONTEXTO%20E%20DIRETRIZES%20%E2%80%94%20CONTINUID.md) | referência | Não entra na matriz 12.2. Não aplicar. |
| [echo_vida_pessoal_relacoes.md](echo_vida_pessoal_relacoes.md) | folded | SoT na ficha. Não integrar de novo. |
| [Leopold_Habsbruck_consolidado.md](Leopold_Habsbruck_consolidado.md) | folded | SoT na ficha. Não integrar de novo. |
| [nia_brooks.md](nia_brooks.md) | folded | SoT na ficha. Não integrar de novo. |
| [Notas_extras_safehouse_e_dinamicas.md](Notas_extras_safehouse_e_dinamicas.md) | folded | SoT na nota da safehouse. Não integrar de novo. |
| [olaria_integrada_pack.md](olaria_integrada_pack.md) | folded | E019 já está em `logs/projetos_ryan.md`. Não integrar de novo. |
| [phase_2.md](phase_2.md) | histórico | Ainda cita ruleset 1.1.0. Não editar nesta integração. |
| [ryan_relacoes_veiculos_patrimonio.md](ryan_relacoes_veiculos_patrimonio.md) | folded | SoT na ficha. Não integrar de novo. |
| [stitch_vida_pessoal_dinamica_crew.md](stitch_vida_pessoal_dinamica_crew.md) | folded | SoT na ficha. Não integrar de novo. |
| [propostas_correcao_pontual_auditoria.md](propostas_correcao_pontual_auditoria.md) | proposta | Segunda versão consolidada. Os oito blocos foram aplicados nos oficiais em `586ec6a`. Não copiar este arquivo por cima do oficial. Seção 13.13 do guia. Não entra na conta de 37. |
| [roteiro_aplicacao_manual_segunda_versao.md](roteiro_aplicacao_manual_segunda_versao.md) | roteiro | Roteiro da aplicação manual da segunda versão. Os oito blocos foram aplicados nos oficiais em `586ec6a`. O roteiro não é arquivo oficial. Não entra na conta de 37. |
| [README.md](README.md) | índice | Este arquivo. |

São 37 nomes de referência no commit `c64c9c0`, com este README naquele commit. `propostas_correcao_pontual_auditoria.md` e `roteiro_aplicacao_manual_segunda_versao.md` são documentação preparatória. Não entram nessa conta de 37 e não são arquivo oficial integrado. Os oito blocos dessa proposta foram aplicados nos oficiais no commit `586ec6a`. O usuário confirmou essa aplicação. Ela não integra o restante de `plans/` nem encerra a seção 12.4. Não houve merge para `feature/linha-estavel`. `adds_lena_.md` está no `.gitignore` e fora do commit. `set_lugares_patch.md` sem sufixo não está na pasta. A limpeza de `plans/` espera validação manual de cada item. Nada foi apagado.

## Fluxo

```text
draft em plans/  →  revisão  →  approved  →  in_progress  →  implementação  →  done
```

Plan mode do Grok (`sessions/.../plan.md`) é rascunho de sessão; **plano canônico de trabalho** = arquivo em `plans/` após aprovação.
