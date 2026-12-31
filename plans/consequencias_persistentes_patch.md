# Revisão de `consequencias/consequencias_persistentes.md`

**Tipo:** patch de integração incremental — não substitui o arquivo inteiro.  
**Base consultada:** versão ativa em `feature/linha-estavel`, mais resumos das sessões 029–036, `board/board_campanha.md`, `logs/downtime_ryan.md`, `relacionamentos/ryan_relacionamentos.md` e `relacionamentos/faccao_relacionamentos.md`.  
**Data da revisão:** 30/12/2026.

> A IA integradora deve aplicar estas alterações sobre o arquivo ativo, preservando o histórico existente. Não substituir o documento inteiro por este patch.

---

## 1. Cabeçalho — atualizar o limite de verificação

**Atual:**  
`Verificado até: sessão 033` e `Última atualização: 06 de Agosto de 2026 (sessão 033)`.

**Alterar para:**

```markdown
**Verificado até:** sessão 036 · **Alterado em:** 30 de Dezembro de 2026

**Última atualização in-game:** 11 de Agosto de 2026 (sessão 036)
```

A data real da revisão é 30/12/2026; a última data in-game coberta pelos resumos consultados é 11/08/2026.

---

## 2. Preservar o histórico anterior

- Manter os registros históricos de 25/06 até 06/08/2026.
- Não reescrever acontecimentos antigos apenas para uniformizar estilo.
- Não apagar referências a logs especializados.
- Não promover possibilidades antigas a fatos confirmados.
- As listas intituladas “Impactos possíveis futuros” são possibilidades registradas naquela época. Não devem ser tratadas como eventos ativos atuais sem confirmação em `event_queue.md`, dossiês ou registros posteriores.
- A sessão 029 a 033 já está parcialmente registrada no arquivo. Evitar duplicar esses acontecimentos.

### Correções de consistência a conferir durante a integração

1. **Reaper e Cutter são pessoas/células distintas.**
   - Reaper liderava a célula da Torre de Transmissão e morreu na operação de 04/07.
   - Ryan recuperou o braço de Reaper em 17/07.
   - Cutter liderava outra célula, identificada em 02/08.
   - O destino posterior de Cutter não está confirmado.
2. **E008:** reconhecimento do corte de Cutter feito em 04/08; debrief com Reyes concluído em 06/08 (sessão 033); sem raid. Não afirmar morte de Cutter, ataque ao acampamento ou vigilância contínua sem nova evidência.
3. **E015:** resolvido em 05/08, com Kaz; o canal reserva foi configurado. Não manter E015 como pendência.
4. **Biotechnica:** investigação E001 e possível retaliação E006 são estados diferentes. Não registrar retaliação como acontecida sem evidência.
5. **Sessões 034–036:** não registraram delta formal de facção, reputação, Heat ou economia. Não inventar um.

---

## 3. Adicionar ao final do histórico — sessões 034 a 036

Inserir após o registro de 06/08/2026 (sessão 033) e antes de `## Regras de uso deste arquivo`:

```markdown
## 07 a 11 de Agosto de 2026 — Olaria e semana de despedida (sessões 034–036)

**07–10/08 — Olaria do Pack (sessão 034):** Ryan trabalhou com um aluno e Tio Gringo na construção de uma estrutura de cinco câmaras, aproveitando o calor residual da forja por meio de serpentina. O primeiro teste foi realizado com copos simples; houve peças imperfeitas, mas o ciclo da estrutura funcionou. Ryan deixou a técnica de cerâmica com o Pack e avisou a cozinha de que o defumador e o secador de alimentos estavam disponíveis quando a forja estivesse ligada.

**Consequência persistente:** o Pack passa a dispor de uma capacidade prática de olaria de cinco câmaras, além da técnica transmitida para continuidade local. A estrutura e a técnica ficam sob uso do Pack; não tratar como projeto que ainda depende da presença de Ryan. Detalhes de execução: `logs/downtime_ryan.md` e `logs/sessao_resumo_034.md`.

**11/08 — Semana de despedida (sessões 035–036):** Ryan decidiu permanecer mais uma semana no Pack para se despedir adequadamente. As conversas com Sasha e Lira foram realizadas. O convite anterior para Night City foi esclarecido: a porta permanece fechada do lado de Valkirya, enquanto o contato de Ryan com Sasha e Lira continua sendo decisão dele. As conversas terminaram sem conflito e o vínculo residual positivo com ambas foi mantido.

**Consequência persistente:** a semana de despedida está em andamento; a partida ao fim dela permanece decisão de Ryan, sem obrigação ou cobrança do Pack. A definição relacional com Valkirya e os vínculos individuais com Sasha e Lira devem permanecer detalhados nos arquivos de relacionamentos, sem duplicar aqui o histórico íntimo ou falas das cenas.

**Estado sistêmico das sessões 034–036:**
- Facções: sem delta formal.
- Reputação: sem delta.
- Heat: sem delta.
- Economia macro: sem delta.
- Estoque: sem delta registrado.
- Consequências de facção: sem delta.
- Downtime de Ryan: olaria concluída na sessão 034; sessões 035–036 sem novo trabalho de projeto.

Referências: `logs/sessao_resumo_034.md`, `logs/sessao_resumo_035.md`, `logs/sessao_resumo_036.md`, `logs/downtime_ryan.md`, `relacionamentos/ryan_relacionamentos.md`.
```

---

## 4. Ajustar as regras de uso

Manter as regras atuais e acrescentar:

```markdown
- Este arquivo registra consequências persistentes já ocorridas. Eventos futuros, possibilidades e gatilhos ainda não ativados pertencem à `event_queue.md`.
- Quando uma consequência for principalmente relacional, técnica, econômica ou de facção e houver arquivo especializado, registrar aqui apenas o efeito duradouro em nível de resumo e apontar para a fonte especializada.
- Não registrar como consequência nova um estado que apenas permaneceu igual. Quando relevante para auditoria, indicar “sem delta” em uma atualização de sessão, sem duplicar a narrativa.
- Uma pendência operacional concluída deve ser removida da fila de pendências e, se gerou efeito duradouro, registrada aqui ou no arquivo especializado apropriado.
```

---

## 5. Referências — conferir, não duplicar

A lista de referências existente já aponta para Board, Dashboard, Reputação, Heat, Event Queue, Economia, relacionamentos e logs. Ao integrar:

- [ ] Manter os links existentes que ainda apontam para arquivos válidos.
- [ ] Confirmar que `relacionamentos/faccao_relacionamentos.md` aponta para a versão definitiva.
- [ ] Confirmar que `event_queue.md` é a fonte de eventos pendentes e condicionais.
- [ ] Não transformar este arquivo em cópia do `event_queue.md`, dos dossiês de facção ou dos arquivos de relacionamento.

---

## 6. Checklist de integração deste arquivo

- [ ] Atualizar cabeçalho para verificação até sessão 036.
- [ ] Preservar os registros históricos existentes.
- [ ] Conferir a distinção Reaper/Cutter.
- [ ] Conferir E008: reconhecimento e debrief concluídos, sem raid; destino de Cutter não confirmado.
- [ ] Conferir E015 como resolvido.
- [ ] Manter E001 investigação e E006 retaliação potencial separados.
- [ ] Acrescentar o registro das sessões 034–036.
- [ ] Registrar a capacidade de olaria como consequência prática do Pack.
- [ ] Registrar a semana de despedida sem convertê-la em obrigação ou evento futuro garantido.
- [ ] Não criar deltas de reputação, Heat, economia ou facções para 034–036.
- [ ] Atualizar regras de uso para separar consequências ocorridas de eventos potenciais.
- [ ] Validar links e referências cruzadas.
- [ ] Relê-lo após a integração e conferir que nenhum histórico foi perdido.

**Status desta revisão:** proposta preparada; ainda não integrada ao arquivo ativo.
