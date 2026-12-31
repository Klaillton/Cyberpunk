# Versionamento das regras

**Finalidade:** versão **mecânica** em vigor — não o estado da campanha.

---

## Ruleset da campanha

| Ruleset | Desde | Notas |
| ------- | ----- | ----- |
| *(pré-camada)* | Sessões 001–016 | Canon narrativo |
| **1.0.0** | 017+ | MVP 00–03 |
| **1.1.0** | 017+ | +04, 08, 09, loadout separado |
| **1.2.0** | 017+ | +05–07; tabelas dano/ROF; eddies |
| **1.3.0** | 017–028 | +10 netrunning, +11 referência. Jogadas dessa faixa ficam como foram |
| **1.4.0** | **029+ (atual)** | Chrome na jogada: número soma, função acontece. Sem retcon de 001–028 |

---

## Módulos

| Arquivo | Versão | Data |
| ------- | ------ | ---- |
| `regras_red/00_integridade_regras.md` | 1.4.0 | 2026-12-29 |
| `regras_red/01_core.md` | 1.1.0 | 2026-10-03 |
| `regras_red/02_combate.md` | 1.2.1 | 2026-12-29 |
| `regras_red/03_ferimentos.md` | 1.2.1 | 2026-11-21 |
| `regras_red/04_armas.md` | 1.0.0 | 2026-08-07 |
| `regras_red/05_cyberware.md` | 1.2.1 | 2026-11-21 |
| `regras_red/06_skills.md` | 1.1.0 | 2026-10-03 |
| `regras_red/07_roles.md` | 1.0.4 | 2026-10-11 |
| `regras_red/08_techie.md` | 1.0.0 | 2026-08-07 |
| `regras_red/09_veiculos.md` | 1.1.1 | 2026-10-11 |
| `regras_red/10_netrunning.md` | 1.0.1 | 2026-10-03 |
| `regras_red/11_referencia.md` | 1.1.0 | 2026-10-03 |
| `house_rules/regras_campanha.md` | 1.2.1 | 2026-12-29 |

**Loadout:** `fichas/ryan_loadout.md`

---

## Changelog

### Documental — 2026-12-29

O ruleset continua **1.4.0**. Sem regra nova e sem retcon de resumo.

- Hierarquia em `00_integridade_regras.md` alinhada a H-IA-01. A versão desse arquivo continua 1.4.0.
- Cutoff das house rules: 017–028 ficam em 1.3.0; 029+ usa 1.4.0. `house_rules/regras_campanha.md` passa a 1.2.1. Esse número é do documento, não do ruleset.
- `02_combate.md` 1.2.1: o resumo novo carimba o ruleset da sessão, hoje 1.4.0.
- `03_ferimentos.md` e `05_cyberware.md` passam a 1.2.1, data 2026-11-21, a acompanhar o texto que já estava no corpo.
- A tabela alcança `07_roles.md` 1.0.4 e `09_veiculos.md` 1.1.1.

### Decisões — 2026-11-21

Valem daqui pra frente. Logs de sessão já escritos não se reabrem (H-RET-01). O ruleset continua **1.4.0**.

| ID | Decisão | Arquivos | Diverge do livro? (pág. PDF) |
| -- | ------- | -------- | ---------------------------- |
| **H-HP-01** | `HP = 10 + 5 × ⌈(BODY + WILL) / 2⌉`. BODY inclui chrome. Seriously Wounded começa quando o HP atual está **abaixo** do limiar (metade do HP máximo, arredondada para cima). Ex.: HP 45 → limiar 23 → SW com HP 22 ou menos. | `03_ferimentos.md`, fichas | Não (págs. PDF 80 e 187) |
| **H-HUM-01** | EMP atual = dezena da Humanidade atual. HL de cada implante: dado cheio; Techie abate 1d6 uma vez por item. A Humanidade registrada é o ponto de partida; terapia anterior leva ao teto (EMP base × 10 − 2 por peça com HL>0). Peça com HL 0 não reduz o teto. Ryan 63/70 é canônico e grandfathered (EMP atual 6, base 7). Cada peça nova com HL>0 reduz o teto em 2. Terapia: Padrão 500 eb, DV 15, 2d6; Extrema 1.000 eb, DV 17, 4d6; 1 semana; Medtech, nunca em si mesmo. Guarda: sem instalação que leve a Humanidade a menos de 20 sem terapia na fila; alerta a ≤ 30. | fichas, `05_cyberware.md` | Parcial. EMP = dezena: pág. PDF 81. HL e terapia: págs. PDF 149, 230–231. Teto, Ryan grandfathered e guarda são da mesa |
| **H-SP-01** | SP do local = maior fonte + 2 por fonte adicional, teto +4. Ryan corpo **15**, cabeça **13** (decisão; a regra literal daria 15). Jax **15**. Escudo e cobertura não entram. | fichas, `ryan_loadout.md`, `05_cyberware.md`, `11_referencia.md` | Sim (pág. PDF 97) |
| **H-KER-01** | +2 em Iniciativa e +2 em cada teste cujo STAT é REF, uma vez por teste. Não soma em Perception nem Evasion. Experimental: revisar após 2–3 combates. | `05_cyberware.md` | Sim (livro: +2 Iniciativa, HL 14/4d6) |
| **H-IP-01** | Saldo de IP das fichas é canônico (ajuste tardio). Não recalcular. Weaponstech do Ryan não foi cobrado como x2. | ficha do Ryan, `06_skills.md` | Sim, no saldo e na exceção do x2 |
| **H-ESC-01** | Escudo da Reina (projeto, não canônico): SP 15 sem ablação; 4 cartuchos de 20 HP (80 HP). A Lesão Crítica atravessa (bônus de 5 direto ao HP). | `fichas/reina_armour_project.md` | Peça da mesa. Lesão Crítica: pág. PDF 188 |
| **H-RET-01** | Logs de sessão não sofrem retcon. Consertar daqui pra frente. | este arquivo | Não se aplica (processo da mesa) |
| **H-IA-01** | Ficha e house rule valem sobre o livro. A IA só corrige mecânica a pedido, com diff e confirmação. | `instrucoes_projeto.md` | Não se aplica (processo da mesa) |

### 1.4.0 — 2026-10-03

- Chrome na jogada. Número soma. Função acontece e não vira dado. Kerenzikov: +2 em iniciativa e em teste de REF, e antecipa o movimento. Sessões já resumidas não se reabrem.
- Grafted Muscle and Bone Lace: +2 BODY (Ryan compra 6, joga 8; HP 45). Reinforced Tendons sem dado e sem double jump. HL não vira bônus.

### 1.3.0 — 2026-08-07

- Fase 4: netrunning MVP + página de referência.
- Fase 5: [auditoria_combates_canonicos.md](../plans/auditoria_combates_canonicos.md) (observação; sem retcon). Finalizar reforçado (HP/SP/HL/loadout/NET).

### 1.2.0 — 2026-08-07

- Fase 3: cyberware, skills, roles, eddies, tabelas loadout.

### 1.1.0 — 2026-08-07

- Fase 2: armas, Maker, veículos, loadout separado.

### 1.0.0 — 2026-08-07

- Fase 1 MVP.
