# Patch — `board/board_campanha.md`

**Base consultada:** `Klaillton/Cyberpunk`, branch `feature/linha-estavel`  
**Referência de estado atual:** sessão 036, ~11/08/2026 à tarde, tenda do Pack.  
**Tipo:** patch incremental. Preservar o histórico de pistas e sessões; substituir apenas os blocos indicados.

## 1. Cabeçalho e missão atual

Atualizar o cabeçalho para:

```markdown
# Campanha Cyberpunk RED - Ryan "Wireghost" Voss

**Data Atual:** ~11 de Agosto de 2026 (tarde) — tenda do Pack  
**Local:** Tenda · Ryan e Valkirya · porta fechada · semana de despedida em andamento
```

Substituir integralmente a seção `## Missão Atual` até antes de `## Pistas Confirmadas` por:

```markdown
## Missão Atual

Ryan "Wireghost" Voss e Valkirya estão na tenda do Pack, na tarde de 11/08 (sessão 036). O ciclo de trabalho que prendia Ryan ao Pack foi encerrado: debrief com Reyes feito; olaria concluída e operacional; destilaria pronta, com o primeiro ciclo sob responsabilidade de Elias. Ryan não precisa permanecer para concluir esses trabalhos.

A semana de despedida está em andamento. As conversas com Sasha e Lira foram feitas na manhã de 11/08. A partida ao fim da semana está disponível, mas é decisão de Ryan; ninguém está cobrando ou impondo destino.

A porta de Night City foi esclarecida em conversa privada entre Ryan e Valkirya: Valk fechou a porta do lado dela; o contato de Ryan é dele. **Somente Ryan e Valk conhecem o conteúdo dessa conversa.** Sasha e Lira não ouviram e não sabem desse esclarecimento (F10).

E015 está resolvido. O canal reserva com Kaz e Sparrow existe, mas Ryan ainda não o utilizou. Steel permanece sem contato, fora do canal e sem custo escrito. A crew e a safehouse continuam em Night City, fora da cena; Ryan ainda não ocupou a casa.

**Norte (SoT):** bloco **NORTE** em [context_pack_atual.md](../logs/context_pack_atual.md). Não duplicar a lista aqui. Em divergência sobre o NOW/L0, vence o context pack.

**Prioridade imediata:**
1. Semana de despedida no Pack, sem transformar as conversas já feitas em obrigação de novas cenas.
2. Tempo no Pack, conforme as escolhas de Ryan.
3. Partida ao fim da semana, quando Ryan decidir.
4. Canal reserva Kaz/Sparrow existe, mas não deve ser acionado automaticamente nem introduzido na conversa íntima da tenda.
5. Destilaria segue com Elias; Ryan não precisa supervisionar o primeiro ciclo.
6. Base militar e raid Cutter permanecem fora de foco.

**Arco L1 + off-screen:** [arco_ativo.md](arco_ativo.md) — consultar sob demanda. O context pack prevalece para o NOW.

**Projetos / estado do Pack:**
- Condor + Corujas operacionais.
- Casas modulares: protótipo externo funcional; revelação ao Pack geral ainda parcial (F11/E012).
- Badlands Node: implementação em andamento; não presumir avanço além do estado confirmado no registro próprio.
- Olaria de cinco câmaras concluída na sessão 034; técnica de peças transferida ao Pack.
- Destilaria pronta; primeiro ciclo sob Elias.
- Assistente de Reyes (cobra mimética): conceito ainda não apresentado.
- Torre remota HMG + compensador: ideia, sem corpo construído.

**Viagem:** E015 / viagem a Night City resolvida na sessão 032; retorno ao Pack em 06/08 e debrief com Reyes concluído na sessão 033. A sessão 036 encerra com Ryan na tenda, durante a semana de despedida.
```

## 2. Pistas Confirmadas

Preservar os registros históricos 022–034. Acrescentar ao final da lista:

```markdown
- **034:** Olaria de cinco câmaras concluída e operacional; técnica de peças transferida ao Pack. Destilaria pronta, primeiro ciclo com Elias.
- **035–036:** Ciclo de despedida no Pack. Conversas com Lira e Sasha feitas em 11/08; esclarecimento privado entre Ryan e Valk sobre a porta de NC. Apenas os dois conhecem o conteúdo dessa conversa.
```

Não reescrever os registros antigos como se tivessem deixado de existir. Eles continuam sendo histórico de pistas e sessões, não a descrição do NOW.

## 3. Rumores e Suspeitas

Substituir a seção atual por:

```markdown
## Rumores e Suspeitas

- **Raffen / Cutter:** reconhecimento em 04/08 e debrief concluídos. Não houve raid. O corte de rio seco foi observado durante a recon, mas não há confirmação de vigilância contínua posterior nem de destino posterior de Cutter. Não afirmar que o acampamento continua no mesmo estado.
- **Biotechnica:** investigação latente; não há confirmação de que identificaram a crew. Possível retaliação continua potencial, não ativada.
- **Sparrow:** falou com Ryan na sessão 032 e integra o canal reserva com Kaz.
- **Steel:** sem contato; fora do canal; nenhum custo escrito.
- Não converter rumor, reputação negativa ou Heat médio em ação automática de facção.
```

## 4. NPCs Importantes

Na tabela existente, atualizar as linhas abaixo:

| Nome | Papel | Relação com Ryan | Notas |
|------|-------|------------------|-------|
| **Lena “Valkirya” Kane** (Ryan: Valk, Morena) | Parceira | Relação consolidada; acordo 019; residual íntimo alto | F15/F21. Participou da conversa privada sobre a porta de NC; só ela e Ryan conhecem o conteúdo. |
| **Lira** | Pack | Residual positivo | Conversa de despedida feita em 11/08. Não sabe o conteúdo da conversa privada Ryan/Valk sobre a porta de NC. |
| **Sasha** | Pack | Residual positivo | Conversa de despedida feita em 11/08. Não sabe o conteúdo da conversa privada Ryan/Valk sobre a porta de NC. |
| **Lina “Sparrow” Park** | Contato NC | Handle Sparrow | Falou com Ryan na 032; integra o canal reserva. Não está no Pack. |
| **Marcus “Steel” Rivera** | Contato NC | Handle Steel | Sem contato; fora do canal; sem custo escrito. |
| **Kaz “The Broker”** | Fixer crew | NC, escondido | Canal reserva com Ryan e Sparrow; não ofereceu job pelo retorno. Não está no Pack. |
| **Reyes / Tio Gringo** | Pack | Liderança / oficina | Debrief feito na 033. Olaria concluída na oficina na 034. |
| **Cutter** | Líder de célula Raffen | Hostil (intel 024/027) | Reconhecimento 04/08 e debrief concluídos; sem raid. Destino posterior não confirmado. |
| **Reaper** | Líder da célula da Torre Raffen | Morto por Ryan na operação da Torre | Distinto de Cutter. Ryan recuperou o braço cibernético de Reaper na sessão 011; peça guardada na oficina do Pack, ainda sem modificação registrada. Ver `economia.md` P008 após integração. |

Não alterar os valores numéricos de reputação nesta tabela ou nas fontes de reputação sem uma alteração confirmada no arquivo `reputacao.md`.

## 5. Facções e Corporações

Manter os valores qualitativos existentes, mas corrigir as notas de Raffen e Biotechnica:

| Facção | Status | Risco | Notas |
| ------ | ------ | ----- | ----- |
| **Pack Nômade** | Aliado | Baixo | Olaria concluída; destilaria sob Elias; semana de despedida em andamento. |
| **Raffen Shiv** | Hostil | Médio | Reputação -50. E008: reconhecimento/debrief concluídos, sem raid; destino posterior de Cutter não confirmado. Não presumir vigilância contínua. |
| **Biotechnica** | Hostil latente | Médio | Reputação -35. Investigação sem confirmação de identificação da crew; retaliação permanece potencial, não ativada. |
| **Arasaka** | Hostil pessoal | Baixo | Ryan evita contato. |

## 6. Atualização e referências

Substituir a linha de atualização por:

```markdown
**Última atualização:** ~11 de Agosto de 2026 (sessão 036)
```

Na seção `## Referências`, manter os links existentes e acrescentar `logs/context_pack_atual.md` e `logs/handoff_atual.md` como referências de retomada. Exemplo:

```markdown
**Estado atual / boot:** [Context Pack](../logs/context_pack_atual.md) · [Handoff](../logs/handoff_atual.md) · [Fatos Duros](../sistema/fatos_duros.md)

**Estado consolidado:** [Consequências](../consequencias/consequencias_persistentes.md) · [Reputação](../reputacao.md) · [Heat](../heat.md) · [Event Queue](../event_queue.md) · [Economia](../economia.md)
```

## 7. Regras de consistência para a integração

- `board/board_campanha.md` é referência consolidada e histórica; não substitui `logs/context_pack_atual.md` como fonte de verdade do NOW/L0.
- `board/arco_ativo.md` descreve L1 e off-screen; também não substitui o NOW do context pack.
- Preservar as pistas antigas como histórico. Não apagar eventos passados só porque deixaram de ser prioridades atuais.
- Não inserir na boca de Sasha ou Lira qualquer informação da conversa privada Ryan/Valk sobre a porta de NC. F10.
- Não dizer que Cutter morreu, que continua no acampamento ou que está sob vigilância contínua. O destino posterior não está confirmado.
- Não confundir Cutter com Reaper. O braço recuperado por Ryan pertence a Reaper e deve ser registrado como P008 em `economia.md` após a integração do patch correspondente.
- Não inventar progresso do Badlands Node, casas modulares ou assistente de Reyes além do que estiver confirmado nas fontes próprias.
- Não alterar reputação ou Heat por inferência. Os valores numéricos permanecem sob responsabilidade dos arquivos próprios.
- O patch não atualiza nem substitui `context_pack_atual.md`, `handoff_atual.md`, `event_queue.md`, `economia.md` ou `consequencias_persistentes.md`; suas revisões continuam independentes.
