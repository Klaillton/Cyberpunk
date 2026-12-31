---
version: 1.4.0
status: stable
last_updated: 2026-12-29
source: Cyberpunk RED core (resumo operacional) + house rules da campanha
---

# Integridade das regras

**Finalidade:** hierarquia, cutoff e proibições.  
**Livro:** `base/Cyberpunk Red.pdf` (em dúvida, abrir o PDF).  
**Resumos em `regras_red/`** = atalhos de mesa/IA — **não** substituem o livro nem a house rule.

---

## 1. Hierarquia

Autoridade da mesa, a mesma de H-IA-01 em [instrucoes_projeto.md](../instrucoes_projeto.md):

```text
1. Ficha, loadout e fatos_duros — o que a pessoa tem e o que já aconteceu
2. House rules escritas e versionamento_regras.md — o que a campanha mudou no livro
3. Decisão provisória desta sessão — perde para 1 e 2; ganha ao livro até o Finalizar
4. O livro (core + DLCs usados) — onde a campanha não mudou
5. Memória da IA — não é autoridade
```

Ficha e `fatos_duros` mandam no estado. A jogada resolve-se em 2–4. Fato fechado não reabre mecânica: logs já escritos ficam como foram (H-RET-01). Correção mecânica vale da sessão seguinte, a pedido, com diff.

Provisória não se cola ao livro nem a uma house rule. Se o jogador não confirmar no Finalizar, na sessão seguinte vale o que já estava escrito.

Isto não é a ordem das cópias. No boot, o arquivo do repo (ou o RAW do GitHub) ganha ao sandbox e à memória do chat. Aí RAW é o arquivo, não o livro.

---

## 2. MECHANICAL_RULESET_CUTOFF

| Campo | Valor |
| ----- | ----- |
| **ID** | F18 · Ruleset **v1.4.0** (atual). 017–028 = 1.3.0, sem retcon. Ver versionamento |
| **Última sessão pré-camada** | **016** (e anteriores) |
| **Primeira sessão com camada** | **017+** |
| **Canon 001–016** | **Intacto** — não re-rolar, não “corrigir” kills/scavs/jobs |
| **Versão atual** | [versionamento_regras.md](../versionamento_regras.md) |

```text
001–016 intactos. 017–028 ficam em 1.3.0. 029+ usa 1.4.0.
```

---

## 3. Ordem de resolução (ação com risco)

```text
1. INTENÇÃO
2. AÇÃO
3. RISCO (há falha / oposição / custo grave?)
4. REGRA (qual módulo?)
5. FICHA (STAT, Skill, gear)
6. MODIFICADORES (só justificados)
7. ROLAGEM (se necessário)
8. RESULTADO
9. CONSEQUÊNCIA
10. ATUALIZAÇÃO DE ESTADO (resumo / ficha / ledgers)
11. NARRAÇÃO
```

- Narrar o desfecho **depois** da resolução.  
- **Proibido:** decidir o sucesso na prosa e depois inventar um d10 que “confirme”.  
- Em operação tática, manter motor de cena **resultado primeiro** ([diretrizes_narrador](../diretrizes_narrador.md) N1b/N8) **com** o resultado mecânico já obtido.

---

## 4. Proibições

| Proibido | Por quê |
| -------- | ------- |
| Inventar bônus de dado. Função de chrome não vira +1. Número que não está em 05 ou na ficha não existe | Quebra integridade |
| Misturar RED / 2020 / 2077 | Sistemas diferentes |
| Sucesso automático sob **risco real** só por ficha alta | Anti-super-herói |
| Rolagem para ação **trivial** | Dice-spam |
| Retcon de outcomes pré-cutoff | F18 |
| Colar house rule dentro de arquivo RAW sem marcar | Contamina SoT |
| Carregar `regras_red/` inteiro no tier-0 | Sandbox esquece |

---

## 5. Módulos (v1.4.0)

| Arquivo | Uso |
| ------- | --- |
| [01_core.md](01_core.md) | Testes, DV, opostos, Luck, quando rolar |
| [02_combate.md](02_combate.md) | Combate, ROF, grupo, stealth attack |
| [03_ferimentos.md](03_ferimentos.md) | HP, SP, SW, Death Save, First Aid |
| [04_armas.md](04_armas.md) | Categorias; stats de item no loadout |
| [05_cyberware.md](05_cyberware.md) | HL, instalação, chrome na jogada (número ou função) |
| [06_skills.md](06_skills.md) | STAT→skill, untrained |
| [07_roles.md](07_roles.md) | Role Abilities da crew |
| [08_techie.md](08_techie.md) | Maker, craft, drones |
| [09_veiculos.md](09_veiculos.md) | Drive, perseguição, Mule |
| [10_netrunning.md](10_netrunning.md) | NET, Interface, ICE (MVP) |
| [11_referencia.md](11_referencia.md) | Atalho 1 página |
| [../house_rules/regras_campanha.md](../house_rules/regras_campanha.md) | Stealth, drones, oficina, HL ficção |
| [../versionamento_regras.md](../versionamento_regras.md) | Versões |

Loadout Ryan: [ryan_loadout.md](../../fichas/ryan_loadout.md).  
Auditoria combates 001–016 (OBSERVAÇÃO): [auditoria_combates_canonicos.md](../../plans/auditoria_combates_canonicos.md).

---

## Changelog

### 1.4.0 — 2026-10-03

- Chrome entra na jogada. Sem retcon das sessões já resumidas em 1.3.0.
- 2026-12-29: hierarquia alinhada a H-IA-01. O diagrama do cutoff deixa de dizer v1.0.0 para 017+. O ruleset não muda.

### 1.3.0 — 2026-08-07

- 10 netrunning, 11 referência (Fase 4).
- Fase 5: auditoria combates canônicos (doc em `plans/`; sem mudança de resolução).

### 1.2.0 — 2026-08-07

- 05 cyberware, 06 skills, 07 roles; loadout com tabelas dano/ROF; eddies.

### 1.1.0 — 2026-08-07

- Módulos 04/08/09; ruleset 1.1.0; link loadout Ryan.

### 1.0.0 — 2026-08-07

- MVP: integridade, cutoff F18, ordem de resolução, proibições.
