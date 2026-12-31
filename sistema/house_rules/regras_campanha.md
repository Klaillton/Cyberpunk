---
version: 1.2.1
status: stable
last_updated: 2026-12-29
source: house rules — campanha Cyberpunk RED (repo)
---

# House rules da campanha

**Hierarquia:** [00_integridade](../regras_red/00_integridade_regras.md) §1 e H-IA-01.  
Estas regras **não** são o livro. No repo, ficha e este arquivo ganham ao livro. A mesa muda uma house rule quando o jogador pede, com diff, no Finalizar. A `version` deste arquivo é a do documento, não o ruleset da campanha.

---

## 1. Cutoff (espelho F18)

- Sessões **≤ 016:** outcomes canônicos nos logs — **sem retcon mecânico**.  
- Sessões **017–028:** ficam em **1.3.0**. Não se reabrem.  
- Sessões **029+:** ruleset **1.4.0** + este arquivo.

---

## 2. Stealth

```text
Não ser percebido  ≠  Ser invisível  ≠  Matar sem teste
```

### Quando testar

Sempre que houver **risco real** de ser visto/ouvido/detectado e a falha mudar a cena (alarme, reforço, perda de surpresa).

### Resolução

1. Ativo: Stealth / Hide / Silence (ou skill equivalente da ficha) + STAT + 1d10.  
2. Passivo: Perception / Awareness do vigia + STAT + 1d10 (**oposto**).  
3. Fatores de ficção → **mods** (não inventar números grandes):

| Fator | Direção típica |
| ----- | -------------- |
| Escuro / cobertura / silenciador | + ao stealth / − à percepção |
| Luz, terreno aberto, barulho | − ao stealth |
| Sensores, câmeras, Kiroshi, drones inimigos | + à percepção ou DV extra |
| Drones aliados (recon, jam) | + ao stealth **se** a ficha/gear justificar e houver ação de setup |
| Alvo em alerta máximo pós-tiro | − ao stealth / + percepção |

4. Falha: detecção parcial ou total — **não** rebobinar; narrar consequência.  
5. Sucesso: permite **ataque com surpresa** ([02_combate](../regras_red/02_combate.md)), ainda com rolagem de ataque/dano.

---

## 3. Drones (fatos duros + mesa)

| Ativo | Regra de mesa |
| ----- | ------------- |
| **Warden** | Terrestre / mochila (F03). **Não voa.** Utilidade, cobertura, projeção, apoio — não “drone aéreo genérico”. |
| **Vespas** (Hornet, Vesper, Barbed) | Recon, EW, distração, combate leve conforme ficha (F12). |
| **Condor / Corujas** | Miméticos = **ave real reconstruída** (F16), não drone pintado. Condor = longe/movimento; Corujas = perto/informação. Operacionais no **Pack**. **Não** assumir no bolso fora do Pack. |
| **Enxame mini-drones** | Só ideia (E017) — sem stats até existir protótipo no SoT. |

Controlar / posicionar drone sob pressão = teste Techie / skill relevante ([01_core](../regras_red/01_core.md)).  
Drones **não** concedem sucesso automático em stealth ou combate.

---

## 4. Anti-super-herói (campanha)

Ryan (e a crew) podem ser **excepcionais** por ficha + prep + gear.

**Proibido:**

- “Ele é o melhor, então acerta sem rolar” sob oposição/risco.  
- +mods sem origem (ficção + regra).  
- Tratar F15 / drama como bônus numérico de combate.

**Permitido:**

- DV realistas para mooks em má posição.  
- Surpresa após stealth bem-sucedido.  
- Prep (recon, jam, silenciador) como **mods listados**.

---

## 5. Empate em testes opostos (MVP)

Vence o **defensor** / status quo (ver [01_core](../regras_red/01_core.md)), salvo o jogador e o narrador acordarem outro desempate **na hora** e registrarem no resumo.

---

## 6. Oficina Pack e craft (1.1.0)

- Trabalhar na **oficina / forja** com Tio Gringo e alunos: vantagem de ficção (**+1** ao total **ou** DV −1), uma vez por tarefa relevante — declarar o mod.  
- **Não** empilhar com outros bônus inventados.  
- Consumir materiais → [economia.md](../../economia.md) no Finalizar.  
- Detalhe Maker: [08_techie](../regras_red/08_techie.md).

---

## 7. Loadout vs ficha (1.1.0)

- Stats detalhados de armas/drones do Ryan: **[ryan_loadout.md](../../fichas/ryan_loadout.md)** (SoT).  
- Ficha principal = personagem + resumo + link.  
- Regras genéricas **não** moram no loadout — `regras_red/`.

---

## 8. Humanity e eddies (1.2.0)

- Ryan “não se importa com Humanity” = **atitude** — HL ainda é registrado ([05_cyberware](../regras_red/05_cyberware.md)).
- Na jogada, chrome é número ou função (05 §4). Função não vira dado.  
- Eddies: faixa em [economia.md](../../economia.md); não inventar riqueza de job não registrado.  
- Stats de arma sem número no loadout: **proibido** inventar d6 — completar loadout no Finalizar.

---

## 9. Agents WIREGHOST (F19) — mesa

**SoT longo:** [plans/agent_security.md](../../plans/agent_security.md) · resumo: [ryan_loadout](../../fichas/ryan_loadout.md).

| Cena | Resolução |
| ---- | --------- |
| Abrir **Vault** | Auth + tempo; **qualquer anomalia = corte** (sem duelo NET no cofre) |
| **Dummy** (Profissional) | Atacante “entra” em L1 falso; Ryan testa detecção (Cybertech / Electronics); real já encerrou |
| **Honeypot** invadido | L0 synthetic + canary; audit; [10_netrunning](../regras_red/10_netrunning.md) se jack formal |
| Path deviation | Narrativa + resposta por Agent (Vault cut / Prof dummy / Honeypot audit) |
| Sync → Vault | Downtime / ação segura; 3ª interface Neural one-shot; falha = sem patch |
| Wipeout Vault | Decisão de cena; possível Surgery/First Aid se físico (Stitch/Doc) |
| Black ICE | Capacidade possível; default gray + cut/dummy; black = **custo** (Heat/trace) |

**≠** drone Warden (F03). Não colocar Pack real no Honeypot.

---

## Changelog

### 1.2.1 — 2026-12-29

- O corte deixa de mandar 017+ para o ruleset 1.2.0. 017–028 ficam em 1.3.0; 029+ usa 1.4.0. Sem regra nova.

### 1.2.0 — 2026-08-07

- HL ficção vs mecânica; eddies; proibição inventar dano de arma.

### 1.1.0 — 2026-08-07

- Oficina Pack, loadout separado, ruleset 1.1.0.

### 1.0.0 — 2026-08-07

- Stealth, drones (F03/F12/F16), cutoff, anti-super-herói, empate MVP.
