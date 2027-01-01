# Roteiro de aplicação manual — segunda versão

**Estado:** roteiro. Não aplicado. Não é patch. Não autoriza a edição por si.

**Fonte única do texto:** [propostas_correcao_pontual_auditoria.md](propostas_correcao_pontual_auditoria.md), segunda versão consolidada. O texto de cada bloco abaixo é o dessa versão, sem paráfrase.

**Matriz válida:** a nota posterior da seção 13.13 de [guia_integracao_cyberpunk_atualizado.md](guia_integracao_cyberpunk_atualizado.md), a tabela cujo cabeçalho é “Segunda versão”. A primeira tabela da seção 13.13 não é instrução de aplicação.

**Branch de leitura:** `auditoria/narracao`, commit `c64c9c0`. Este roteiro não altera oficiais, o guia, o README nem a proposta.

Cada bloco vale sozinho. Aplicar um não aplica os outros. A seção 12.4 continua aberta. O critério (f) não está cumprido. Aplicar um bloco, mais tarde, não confirma a integração.

Não criar quantidade, lote, data nova, rolagem, equipamento, volume ou resultado de produção. Não atribuir a um NPC o que a segunda versão não lhe atribui.

## Cobertura da matriz posterior

| Linha da matriz posterior | Bloco deste roteiro |
|---|---|
| A4 diz que o Node avançou | 1 |
| Três linhas de `arcos_encerrados.md` | 3 |
| A conclusão L mistura a conversa da tenda | 2 |
| A nota de Sasha, e Lira na mesma linha | 4 |
| O pulso do Tio | 5 |
| Sessão 010 na cronologia e nas consequências | 6 e 8 |
| Cronologia de 16–21/07 | 7 |

As quatro pendências do fim da proposta não têm bloco aqui.

## Regras de colocação

A segunda versão fixa as palavras. Em cinco sítios ela não fixa o encaixe no parágrafo. A regra abaixo é uma só, para a aplicação não escolher outra.

1. **Blocos 6 e 7.** “Acrescentar na mesma entrada” vira um item novo da lista Markdown já usada nesse trecho, imediatamente depois do ponto histórico. O item novo começa na coluna zero, com o mesmo marcador dos vizinhos: hífen e espaço (`- `), sem indentação extra. O texto aprovado fica depois do marcador. Não vira parágrafo solto. O ponto histórico fica letra por letra, e o item seguinte já existente também.
2. **Bloco 8.** “No fim desse parágrafo” é o parágrafo que termina em “Destilaria e estufa seguiram sob o núcleo técnico.” A lista **Impactos** não recebe o acréscimo.
3. **Bloco 2.** Os rótulos **Conclusão conhecida:** e **O que permanece:** ficam. Substitui-se só a prosa de cada um. A fonte canônica continua a citação textual já escrita. Não se cria link Markdown.
4. **Bloco 5, evento.** O marcador de data do ponto já escrito fica. O texto aprovado substitui o que vem depois do travessão. Esse texto já começa pela frase histórica.
5. **Bloco 4.** A nota aprovada substitui a nota inteira da célula. Ela já contém a frase de 019. Não se acrescenta ao lado da nota velha.

Não há segunda leitura segura destes cinco encaixes.

## 1. A4 — Node

**Arquivo:** [campanha/plano_diretor.md](../campanha/plano_diretor.md)

**Identificador:** `### A4 — O Pack: legado que continua sem Ryan`, lista **Pontos de partida registrados**, o ponto que começa por “O Badlands Node avançou”.

**Operação:** substituir. O marcador de lista permanece. Só a frase muda.

**Texto aprovado:**

```text
O Badlands Node foi aprovado por Reyes em 03/07. Mara, Tomas e Elias têm responsabilidades distribuídas. Essa distribuição não confirma filtragem nem biodigestor instalados, testados ou em operação.
```

**Histórico que permanece:** os outros pontos de A4, a tabela de relógios, a linha de Raffen/Cutter e o grupo das casas. A tabela E007 do mesmo arquivo não se edita neste bloco.

**Verificação:** o ponto A4 contém o texto aprovado. A frase “O Badlands Node avançou com responsabilidades distribuídas entre Mara, Tomas e Elias.” não permanece nesse ponto. Os pontos de casas, olaria, destilaria e semana de despedida continuam como estavam. A tabela E007 continua “Aprovado. Estágio técnico de filtragem e biodigestor não confirmado.”

**Dependências:** nenhuma. O bloco 3 escreve outro limite de E007 noutro arquivo. Não se mistura o texto dos dois.

## 2. Conclusão L

**Arquivo:** [campanha/arcos/arcos_encerrados.md](../campanha/arcos/arcos_encerrados.md)

**Identificador:** `### L. Conversas de despedida com Sasha e Lira`. Dois sítios: a prosa de **Conclusão conhecida:** e a prosa de **O que permanece:**.

**Operação:** substituir a prosa de cada rótulo. Os rótulos ficam.

**Texto aprovado, no lugar da conclusão:**

```text
Ryan conversou separadamente com Lira e com Sasha na manhã de 11/08.

Lira, no pátio, ouviu o que foi dito nessa conversa: discrição sobre o momento íntimo anterior, os pássaros ficam, e a porta de Night City foi referida como fechada por Valkirya.

Sasha, na oficina, ouviu que o convite era de Ryan. A conduta dela nessa conversa foi segurar a porta fechada por Valkirya e não atravessar no meio dos dois. O residual positivo manteve-se.

As duas conversas da manhã esclareceram o convite de visita futura como amigos.

O esclarecimento posterior, na tenda, ficou entre Ryan e Valk. Valk fechou a porta do lado dela; o contato de Ryan com Sasha e Lira é dele. Sasha e Lira não ouviram essa conversa. Não lhes atribuir “do lado dela” nem “o contato é dele”.
```

**Texto aprovado, no lugar do parágrafo de “O que permanece”:**

```text
A semana de despedida no Pack continua. As duas conversas da manhã estão feitas. A despedida geral e a partida não estão encerradas. Partir ao fim da semana é decisão de Ryan, sem cobrança. A fórmula “sem cobrança” tem fonte no board (`board/board_campanha.md`: “Ninguém cobra”; `board/arco_ativo.md`: “Ninguém cobra nem transforma a permanência em obrigação”). Não está no resumo 036.
```

**Histórico que permanece:** o título, **Estado:** Etapa encerrada, **Sessão:** 036 · 11/08/2026, e a linha **Fonte canônica:** com `logs/sessao_resumo_036.md` e `logs/handoff_atual.md`. A frase “Semana combinada” não entra neste arquivo.

**Verificação:** a conclusão separa a manhã da tenda. Lira não fica com “do lado dela” nem com “o contato é dele”. Sasha ouve que o convite era de Ryan; segurar a porta está escrito como conduta. “Como amigos” está nas duas conversas da manhã. A tenda diz que Sasha e Lira não a ouviram. “Semana combinada” não aparece no arquivo. A fonte canônica continua textual, sem link Markdown novo. “Sem cobrança” continua acompanhado da fonte no board.

**Dependências:** nenhuma. O bloco 4 não recebe o conteúdo da tenda. Este bloco não edita `reputacao.md`.

## 3. E008, E007 e E012

**Arquivo:** [campanha/arcos/arcos_encerrados.md](../campanha/arcos/arcos_encerrados.md)

**Identificador:** seção `## 3. Itens que não devem ser arquivados como arcos encerrados`, as três linhas cujo primeiro campo é “Vigilância da célula Cutter (E008)”, “Badlands Node (E007)” e “Casas modulares (E012)”.

**Operação:** substituir só essas três linhas. O cabeçalho da tabela fica.

**Texto aprovado:**

```text
| Célula Cutter (E008) | Residual, sem ação | Patrulha associada destruída em 02/08. Recon 04/08 e debrief da 033 feitos, sem raid. Destino de Cutter e estado atual da célula desconhecidos. Sem vigilância contínua confirmada. |
| Badlands Node (E007) | Em andamento, só como status macro | Aprovado em 03/07. Papéis de Mara, Tomas e Elias delegados. Filtragem e biodigestor não confirmados como instalados, testados ou em operação. |
| Casas modulares (E012) | Em andamento no grupo que já viu | E014 é a resposta de Reyes nesse grupo: Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes. O restante do Pack não foi informado. Sem produção em escala, sem equipe de produção e sem casas entregues. Não é revelação pendente ao Pack. |
```

A primeira coluna de E008 passa a “Célula Cutter (E008)” porque essa é a linha aprovada. Não é outro evento.

**Histórico que permanece:** E001, E006, E011, E016, E004, E017, E018, E019, a relação Ryan × Valk, a semana de despedida como linha aberta, e a crew em Night City.

**Verificação:** as três linhas novas estão uma vez. “Vigilância da célula Cutter”, “Implementação ainda em progresso.” e “a revelação ao Pack ainda constava pendente.” não permanecem. As outras linhas da tabela estão iguais. E008 não declara Cutter morto nem o acampamento destruído. E007 não declara filtragem nem biodigestor instalados. E012 não declara produção em escala, equipe de produção nem casas entregues.

**Dependências:** nenhuma com o bloco 2. Os dois editam o mesmo arquivo em sítios diferentes. Qualquer ordem serve. O bloco 1 não se copia para esta tabela.

## 4. Reputação de Lira e de Sasha

**Arquivo:** [reputacao.md](../reputacao.md)

**Identificador:** tabela **Pack Badlands**, coluna Notas, linhas **Lira** e **Sasha**.

**Operação:** substituir a nota inteira de cada uma. Os números ficam.

### Lira

**Texto aprovado:**

```text
Pós-viagem 019: “foi bom / chama de novo”; overwatch; aberta a novas saídas. Conversa de despedida feita na 036. Sem delta numérico.
```

O valor continua **+28**.

### Sasha

**Texto aprovado:**

```text
Pós-viagem 019: “não some sem avisar”; despedida calorosa. Conversa de despedida feita na 036. Sem delta numérico.
```

O valor continua **+20**.

**Histórico que permanece:** Pack +78, Raffen -50, Biotechnica -35, e as outras linhas numéricas. O cabeçalho “Sessões 034–036 sem delta numérico” e a data “Alterado em: 31 de Dezembro de 2026” permanecem. “Despedida calorosa” permanece na nota de Sasha, como fato de 019. A nota não declara que a cautela de 019 terminou. Nenhuma das duas notas recebe a conversa da tenda.

**Verificação:** Lira continua +28 e Sasha continua +20. Pack continua +78, Raffen -50, Biotechnica -35. As notas novas aparecem uma vez. A nota de Sasha ainda contém “despedida calorosa” e não contém “ainda não fechada”. Nenhuma das duas contém “do lado dela” nem “o contato é dele”. `fichas/npc/sasha.md` e `fichas/npc/lira.md` não foram abertas para edição.

**Dependências:** nenhuma. O bloco 2 não fornece frase para estas notas.

## 5. Pulso de Tio Gringo

**Arquivo:** [pulso_do_mundo/pack_badlands/tio_gringo.md](../pulso_do_mundo/pack_badlands/tio_gringo.md)

**Identificador:** duas operações no mesmo arquivo.

### 5.1 Nota de leitura

**Identificador:** a linha **Escopo:** Badlands — oficina/forja do pack.

**Operação:** acrescentar, imediatamente depois dessa linha, antes de `## Motivações Atuais`.

**Texto aprovado:**

```text
**Leitura:** pulso parado em 03/08 (sessão 026). Não foi re-rolado. A presença documentada depois dessa data é a forja de 05/08 (resumo 029), a forja de 06/08 (resumo 033) e o início da olaria na manhã de 07/08, com um aluno (resumo 034). Os resumos não nomeiam o Tio na construção de 07–10/08 nem no teste de 10/08. Essas oficinas não são pulso novo e não entram neste arquivo. “Pedido de recruta”, no gancho em presente, é a linguagem deste pulso de 03/08. Não inferir que ele ouviu a conversa privada da porta nem que foi informado da semana de despedida.
```

### 5.2 Evento de 11–14/07

**Identificador:** o ponto `- **11–14/07/2026** —` cujo texto é “Time de produção no projeto casas; co-apresentação a Reyes (14/07). Orgulho dos alunos no protótipo.”

**Operação:** substituir o texto depois do travessão. O marcador de data fica.

**Texto aprovado:**

```text
Time de produção no projeto casas; co-apresentação a Reyes (14/07). Orgulho dos alunos no protótipo. Este rótulo é o registo datado do pulso. Não significa equipe permanente nem linha de produção coletiva. O restante do Pack não foi informado.
```

### O que este bloco não faz

O gancho “Decide sozinho prioridade de forja vs pedido de recruta se Ryan não intervém.” permanece. “Pedido de recruta” não se troca por “pedido de oficina”.

**Histórico que permanece:** **Última atualização:** 03 de Agosto de 2026 (sessão 026). Motivações, perguntas, a relação com Ryan, os outros eventos datados, inclusive “Elias (recruta)” em 03/07, e o gancho “pedido de recruta”. O pulso não passa a 11/08.

**Verificação:** a data do cabeçalho continua 03/08, sessão 026. A nota de leitura está depois do escopo e não diz que o Tio esteve na construção de 07–10/08 nem no teste de 10/08. O evento de 11–14/07 ainda começa por “Time de produção no projeto casas” e contém a ressalva. O gancho ainda diz “pedido de recruta” e não diz “pedido de oficina”. A relação com Ryan continua “Ainda observa se Ryan planeja partir”. A nota de leitura não lhe atribui a conversa da porta nem a semana de despedida. `fichas/npc/tio_gringo.md` não foi editada.

**Dependências:** nenhuma. As duas operações deste bloco usam ancoragens diferentes. Qualquer ordem serve.

## 6. Cronologia da sessão 010

**Arquivo:** [campanha/cronologia_campanha.md](../campanha/cronologia_campanha.md)

**Identificador:** `### 05–09/07/2026 — Scav de materiais e início da produção das casas`, marcado **[REGISTRADO — Sessão 010]**, o ponto “O Badlands Node avança com biodigestor e filtragem de água sob responsabilidade distribuída.”

**Operação:** acrescentar um item de lista imediatamente depois do ponto histórico, antes de “A scav de containers inteiros fica planejada para o dia seguinte.” O item novo respeita a lista já usada no bloco: coluna zero, marcador `- `, igual aos itens vizinhos, sem indentação extra. O texto aprovado entra depois desse marcador. Não vira parágrafo solto. O ponto histórico não se edita.

**Texto aprovado:**

```text
Esta frase é o registo da sessão 010. O resumo diz que biodigestor e filtragem tomavam forma. Não confirma instalação, teste ou operação.
```

**Histórico que permanece:** a frase “O Badlands Node avança com biodigestor e filtragem de água sob responsabilidade distribuída.” e o resto do bloco 05–09/07. `logs/sessao_resumo_010.md` não se reescreve.

**Verificação:** a frase histórica continua intacta, ainda como item de lista. O texto aprovado está no item seguinte, com o mesmo `- ` dos vizinhos, uma vez, dentro do bloco da sessão 010. Não está em parágrafo solto nem no bloco 16–21/07. O resumo 010 não mudou.

**Dependências:** nenhuma. O bloco 7 é outra entrada do mesmo arquivo. O bloco 8 usa outra frase, noutro arquivo. Não se copia o texto de um para o outro.

## 7. Cronologia de 16–21/07

**Arquivo:** [campanha/cronologia_campanha.md](../campanha/cronologia_campanha.md)

**Identificador:** `### 16–21/07/2026 — Expansão de atividades e preparação de saída`, o ponto “O Pack continua avançando em projetos de autonomia, incluindo água, biodigestor, produção e estruturas.”

**Operação:** acrescentar um item de lista imediatamente depois do ponto histórico, antes de “Há uma incursão/observação relacionada a uma torre Raffen e uma base militar”. O item novo respeita a lista já usada no bloco: coluna zero, marcador `- `, igual aos itens vizinhos, sem indentação extra. O texto aprovado entra depois desse marcador. Não vira parágrafo solto. O ponto histórico não se edita.

**Texto aprovado:**

```text
Esta entrada não é relatório de instalação. O único registo que nomeia biodigestor e filtragem a tomar forma é a sessão 010. Os resumos 012, 013 e 015 falam em progresso ou segundo plano do Node, sem componente instalado confirmado.
```

**Histórico que permanece:** a frase “O Pack continua avançando em projetos de autonomia, incluindo água, biodigestor, produção e estruturas.” e o resto desse bloco, inclusive a marca de lacuna.

**Verificação:** a frase histórica continua intacta, ainda como item de lista. O texto aprovado está no item seguinte, com o mesmo `- ` dos vizinhos, uma vez, dentro de 16–21/07. Não está em parágrafo solto. Não substitui a frase da sessão 010. Não afirma instalação.

**Dependências:** nenhuma. Não se move este texto para o bloco da sessão 010.

## 8. Consequências da sessão 010

**Arquivo:** [consequencias/consequencias_persistentes.md](../consequencias/consequencias_persistentes.md)

**Identificador:** `## 05 a 09 de Julho de 2026 - Scav de Materiais e Produção das Casas Modulares (sessão 010)`, o parágrafo que contém “Cerca em estrela e **Badlands Node** (biodigestor + filtragem de água) avançaram em paralelo.” e termina em “Destilaria e estufa seguiram sob o núcleo técnico.”

**Operação:** acrescentar no fim desse parágrafo, depois do ponto final de “núcleo técnico.”

**Texto aprovado:**

```text
A frase de avanço do biodigestor e da filtragem é o registo da sessão 010. Não confirma instalação, teste ou operação posterior.
```

**Histórico que permanece:** o parágrafo inteiro, incluindo “avançaram em paralelo” e “Isso não cria uma equipe de produção que permaneça.” A lista **Impactos**, incluindo “Não é equipe de produção ativa.” O miolo das outras sessões, o acréscimo 034–036 e a fronteira da porta privada.

**Verificação:** a frase histórica “avançaram em paralelo” continua. O texto aprovado está no fim do mesmo parágrafo, uma vez. A lista **Impactos** não o contém. As outras seções do arquivo não o contêm. O resumo 010 não mudou.

**Dependências:** nenhuma. A frase do bloco 6 não se cola aqui.

## Fora deste roteiro

Não editar, nesta aplicação:

- `fichas/npc/sasha.md`
- `fichas/npc/lira.md`
- `logs/sessao_resumo_010.md`
- `fichas/npc/tio_gringo.md`
- `logs/handoff_atual.md`
- a primeira tabela da seção 13.13
- o guia e o README, que não são destino dos oito blocos

Não copiar “Semana combinada” para fora de `logs/sessao_resumo_036.md`. Não re-rolar o pulso do Tio até 11/08. A data do pulso continua 03 de Agosto de 2026 (sessão 026).

As quatro pendências do fim da proposta ficam fora desta aplicação. Não há texto de substituição para elas:

1. Estado atual das fichas de Sasha e de Lira.
2. A expressão “linha de produção” no resumo da sessão 010.
3. A divergência entre a ficha de Tio Gringo e a cronologia de 14/07.
4. A referência à porta de Night City no handoff.

## Depois de todos os blocos que forem autorizados

- Cada bloco aplicado usa só o texto da sua seção.
- Os números de reputação continuam +78, -50, -35, Sasha +20, Lira +28.
- Sasha e Lira não ficam com a conversa da tenda.
- O Tio não fica com a porta nem com a semana de despedida, e a presença escrita não cobre 07–10/08.
- As frases de julho que este roteiro manda manter continuam no sítio original.
- A seção 12.4 continua aberta até confirmação escrita do usuário. Este roteiro não é essa confirmação.
