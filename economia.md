# Economia Persistente

**Verificado até:** sessão 033 · **Alterado em:** 21 de Novembro de 2026

**Última atualização:** 2026-08-06 in-game / 2026-11-21 real (caixa fechado)

> **Dinheiro / macro** = seções abaixo.  
> **Micro-recursos** = [Atores · Estoque · Ryan mínimo](#atores-produtores--consumidores).  
> Consulta: `[Estoque]` — [comandos_jogador.md](sistema/comandos_jogador.md) § K.  
> **Não** carregar ledger inteiro no tier-0.

## Situação Financeira - Ryan "Wireghost" Voss

| Item | Valor / Status | Observações |
| ---- | -------------- | ----------- |
| **Eddies (eb) em mãos** | **2.200 eb** | Reserva de **despesas mensais pessoais** do Ryan: base **2.500 eb** (fechada pelo jogador em 21/11/2026) − **300 eb** do ad anônimo (3 dias × 100), já gasto. No Pack ele paga com **trabalho**, não com dinheiro; a riqueza real dele é **recurso para alocar em projeto** (material em off do jogador, a incorporar; ver `fichas/notas_narrador/ryan_valor_pack.md`). |
| Dívidas | Nenhuma registrada | — |
| Contratos pendentes | Ad anônimo (E015): **encerrado** após ~3 dias (300 eb pagos). Sem débito recorrente. | 1º pacote 30/07; 2º+3º salto 02/08; caixa 03/08; token gasto 05/08 (032). |
| Custos operacionais | Baixos no Pack | Hospedagem × trabalho técnico |
| Lifestyle atual | Pack (subsistência + oficina) | Em NC: ver [Lifestyle](#lifestyle-atalho-red) |

### Lifestyle (atalho RED)

| Nível | Custo mensal (ordem de grandeza) | Notas campanha |
| ----- | -------------------------------- | -------------- |
| Kibble / street | ~100–500 eb | Sobrevivência |
| Pack Badlands | ~0 eb cash (trabalho) | Estado atual de Ryan |
| Average NC | ~1.000–2.500 eb | Safehouse barato, comida |
| Comfortable | ~3.000–5.000+ eb | Exige job/Kaz |

Regras de compra/venda genéricas: DV Trading/Streetwise se risco; preço × disponibilidade.

## Economia do Pack de Badlands

| Item              | Status                           | Impacto de Ryan                 |
| ----------------- | -------------------------------- | ------------------------------- |
| Autonomia técnica | Em crescimento forte             | Linha de produção + ensino na oficina |
| Defesa            | Fortemente melhorada             | Perímetro + Mule + cerca **concluída** + **Condor/Corujas** |
| **Badlands Node** | Aprovado; estágio técnico não confirmado | Sem filtragem nem biodigestor instalados. Mara, Elias e Tomas são membros estabelecidos |
| Destilaria        | Elias responsável autônomo       | Pequena produção experimental inicial de bebida destilada; sem volume nem rendimento |
| Materiais         | Depósito reforçado               | Scavs 05/07 + 10/07; **chrome/componentes torre** 16–17/07 |
| **Casas modulares** | Protótipo no grupo que já o viu | Sem escala, sem equipe de produção e sem casas entregues (E012/E014) |
| **Drones miméticos** | Condor + Corujas operacionais | Valor operacional (alerta 15–40 min); demo 20/07 |
| **Módulo de sinal Condor** | Operacional (021–026) | 1º pacote 30/07; voos 02/08; **leste visual 03/08 ainda no ar** (Sasha/Lira) |

## Observações Econômicas Gerais

- Ryan está trocando **trabalho técnico** por hospedagem e proteção no Pack.
- **Ad anônimo:** 1º débito de 300 eb aplicado (30/07). Próximos débitos conforme renovação.
- O Pack segue com autonomia técnica no que já foi entregue. Casas: conhecem Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes. O restante do Pack não foi informado. Sem aprovação de produção em escala.

**Possíveis Futuros Impactos Econômicos:**

- Protótipo de casas modulares pode reduzir custo de habitação e atrair famílias.
- Jobs futuros trazidos por Kaz podem trazer dinheiro.
- Se a Biotechnica descobrir a crew, pode gerar custos de segurança ou fuga.

---

## Atores (produtores / consumidores)

**Finalidade:** quem **pode** produzir ou consumir (capacidade). Qty de lotes → § Estoque.  
**Genérico:** qualquer região — acrescentar linhas (ex. stash NC) sem mudar o schema.

| ID | Ator | Tipo | Local padrão | Produz (capacidade) | Consome / usa | Notas |
| -- | ---- | ---- | ------------ | ------------------- | ------------- | ----- |
| A-ELI | Elias | NPC · destilaria | Badlands · Pack · destilaria | refino/processamento; **sabões**; **óleos** (c/ insumos) | matéria vegetal, scav químico | Destilaria e processamento, sem volume. Não prova o Node. [ficha](fichas/npc/elias_recruit.md) |
| A-MAR | Mara | NPC · estufa | Badlands · Pack · estufa | seiva/resina/ciclo bio-água (insumos) | água, nutrientes, tempo de cultivo | Estufa e água/biologia. Não prova filtro nem biodigestor. [ficha](fichas/npc/mara_recruit.md) |
| A-TOM | Tomas | NPC · mecânica | Badlands · Pack · oficina | protótipos mecânicos, apoio peças | sucata, tempo | Suporte mecânico. Sem monitoramento. Não prova o Node. [ficha](fichas/npc/tomas_recruit.md) |
| A-OFC | Oficina Pack (Tio Gringo + alunos) | facility | Badlands · Pack · oficina | metalurgia, peças | chapas, perfis, sucata | Sem linha de produção de casas. [Tio Gringo](fichas/npc/tio_gringo.md) |
| A-NOD | Badlands Node | sistema | Badlands · Pack | nenhum output confirmado | residual orgânico, manutenção | E007 aprovado. Filtragem e biodigestor não confirmados. |
| A-PCK | Pack (comum) | facção | Badlands · acampamento | — (consome coletivo) | higiene, comida, peças, combustível | “o pack tem…” |
| A-RYA | Ryan | PC | móvel · oficina Pack | drones, protótipos, reparos, custom chrome | componentes, chrome scav, tempo | **≠** loadout da ficha |
| A-VAL | Valk / Mule | crew | Mule · tenda | — | munição, combustível, kit campo | equipe Valk+Mule |
| A-NC | *(placeholder NC)* | — | Night City | preencher em jobs/safehouse | — | ativar ao operar em NC |

**Qtd (faixas):** `nenhum` · `pouco` · `alguns` · `bastante` · `lote` · `esgotado` (número só se o jogo exigir).

---

## Estoque (itens / lotes)

> Atualizar no **Finalizar** se criou, consumiu, scavou ou transferiu.

| ID | Item | Onde (região · local) | Guardião | Qtd | Origem | Notas |
| -- | ---- | --------------------- | -------- | --- | ------ | ----- |
| P001 | Sabonetes artesanais (destilaria) | Badlands · Pack (higiene comum) | A-PCK / A-ELI | alguns | ~004–005 | Produção local |
| P002 | Óleo aromático (laranja + alecrim) | Badlands · tenda Ryan & Valk | A-RYA | pouco | 005 (02/07) | Uso pessoal |
| P003 | Chrome / componentes eletrônicos (torre) | Badlands · Pack · depósito/oficina | A-RYA / A-OFC | bastante | 012 (16–17/07) | Material Condor/Corujas |
| P004 | Material estrutural scav (chapas/containers) | Badlands · Pack · depósito | A-OFC / A-PCK | bastante | 010–011 | Casas / cerca |
| P005 | Látex/polímero (teste enxame) | Badlands · destilaria (pedido) | A-ELI | nenhum ainda | 014 | Sob demanda |
| P006 | Resina/seiva (teste enxame) | Badlands · estufa (pedido) | A-MAR | nenhum ainda | 014 | Sob demanda |
| P007 | Módulo de sinal Condor | Badlands · oficina / Condor | A-RYA | 1 (protótipo) | 020–022 | Operacional e refrigerado; **no ar** 02/08 |
| P008 | Braço de Reaper | Badlands · Pack · depósito/oficina | A-RYA / A-OFC | 1 | 012 (16–17/07) | Scav da torre. Não é P003. Não está no loadout. Sem modificação, valor ou estado de conservação escritos. Fonte: [sessao_resumo_012.md](logs/sessao_resumo_012.md) |

### Histórico / esgotado

| ID | Item | Notas |
| -- | ---- | ----- |
| — | *(vazio)* | Mover linhas esgotadas para cá em vez de apagar |

**Nota 029:** uso de material já na oficina (polímero sobra drones, relé, fio, discos) sem qty anterior definida; registrado sem número. Não cria lote novo.

---

## Ryan — estoque mínimo e itens soltos

**Loadout tático / chrome / drones nomeados** → [ryan_loadout.md](fichas/ryan_loadout.md).

### Mínimo em corpo / marcha

| Item | Qtd | Notas |
| ---- | --- | ----- |
| Bolsa de ferramentas + kit de reparo | 1 | Ficha § Outros |
| Componentes básicos p/ drones | pouco | reparo de campo |
| Agent stack WIREGHOST | Honeypot · Profissional · Vault | F19 |
| Máscara tática meia-face | 1 | quase sempre |
| Vespas + Warden | loadout | F03 F12 |
| Chip E015 (casca em branco, sem token) | 1 | Dead drop 101 03/08; aberto 04/08 (028); payload em wipe 05/08 (032). Não autentica. Não abre canal. Não é um segundo token. Casca no Warden (compartimento morto). Reuso só quando Ryan disser. |

### Oficina / depósito pessoal (Pack)

Isto é o pátio de material do Pack. Não é o depósito privado de luxo do Ryan em NC. Esse fica na [nota de narrador](fichas/notas_narrador/ryan_veiculos_relacoes.md) e a Valk ainda não conhece.

| Item | Qtd | Notas |
| ---- | --- | ----- |
| Sobras chrome/componentes | alguns | P003 |
| Enxame mini-drones | — | só ideia 014 |

### Compartilhado tenda / uso pessoal

| Item | Qtd | Notas |
| ---- | --- | ----- |
| P002 Óleo aromático | pouco | ver § Estoque |

---

## Referências

- [Board](board/board_campanha.md) · [Consequências](consequencias/consequencias_persistentes.md) · [Dashboard](sistema/dashboard_contexto.md)
- [Ficha Ryan](fichas/techie%20-%20ryan_wireghost_voss.md) · [Downtime](logs/downtime_ryan.md) · [Sessão 029](logs/sessao_resumo_029.md)
- Relacionados: [Reputação](reputacao.md) · [Heat](heat.md) · [Event Queue](event_queue.md)
- [Pack Badlands](facoes/pack_badlands.md) · Comando: [comandos_jogador.md](sistema/comandos_jogador.md) § K
