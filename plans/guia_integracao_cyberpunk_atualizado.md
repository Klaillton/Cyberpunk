# Cyberpunk RED — Guia de Integração
## Consolidação da auditoria — Etapa 3.3

**Branch de referência:** `feature/linha-estavel`  
**Escopo:** instruções para integração manual pelo usuário. Este guia não autoriza nem registra aplicação técnica de patches no repositório.

---

## 1. Regras de integração

1. `plans/` é staging; a presença de um arquivo não significa que deva ser copiado automaticamente.
2. Comparar cada plano com o arquivo oficial e classificar como substituição integral, patch, novo documento, referência, histórico ou cancelado/substituído.
3. O assistente não aplica patches nem modifica arquivos oficiais. O trabalho termina no guia final de integração.
4. Não declarar integração concluída sem validação do usuário.
5. Aproveitar blocos temporários no guia antes de removê-los das versões definitivas.
6. Não fundir documentos apenas por semelhança temática:
   - `campanha/faccoes/`: orientação narrativa, contexto, motivações e evolução das facções.
   - `facoes/`: fichas/referências objetivas, mecânicas e anotações das facções.
   - `relacionamentos/faccao_relacionamentos.md`: estado relacional entre facções e crew.
   - `reputacao.md`: valores numéricos de reputação.
   - `heat.md`: exposição, investigação e risco operacional.
7. Respeitar F10: NPCs só conhecem o que presenciaram, receberam por relato ou descobriram de forma plausível. Separar o que aconteceu, o que o narrador sabe e o que cada personagem sabe.
8. Não inventar quantidades, produção, lotes, estados operacionais, sobreviventes, decisões ou acontecimentos sem registro.

## 2. Pack Badlands — decisões consolidadas

### Responsabilidades e autonomia

Mara, Elias e Tomas não são recrutas em integração; são membros estabelecidos do Pack e exercem autonomia operacional:

- **Mara:** estufa, hidroponia, água e ciclo biológico.
- **Elias:** refinaria, processamento e destilaria.
- **Tomas:** mecânica, manutenção e logística de suporte às instalações. Não responde por processos biológicos ou químicos.
- **Reyes:** liderança, segurança, prioridades coletivas, relações externas e decisões estratégicas.
- **Tio Gringo:** oficina, forja, usinagem e formação prática.
- **Rusty:** garagem, veículos e manutenção veicular.

As instalações pertencem ao Pack/coletivo, não são projetos privados de Ryan.

### Badlands Node

- Badlands Node v0.1 foi aprovado por Reyes na sessão 007 (03/07/2026).
- Escopo: Água + Biodigestor.
- Mara e Tomas receberam responsabilidades de implementação; Elias participa nas áreas de processamento/destilaria.
- Materiais para o protótipo foram encontrados no depósito.
- Aprovação, delegação e disponibilidade de materiais não comprovam construção ou implementação concluída. Não afirmar estágio atual sem registro próprio.

### C13 — Destilaria

A formulação anterior “instalação pronta / primeiro ciclo sob responsabilidade de Elias” foi superada pela decisão posterior registrada na seção 11.3. Estado consolidado:

> A destilaria está em pequena produção experimental inicial de bebida destilada, sob responsabilidade autônoma de Elias. Não especificar volume, rendimento, teor alcoólico, lote comercial ou frequência sem novo registro. A continuidade operacional não depende da presença de Ryan.

Cerveja, se introduzida, deve ser registrada como processo fermentativo separado; não é produto da destilação.

### C14 — Casas modulares

A seção antiga que restringia o conhecimento a Ryan e Reyes está substituída pela correção canônica da seção 11.2. O grupo que conhece o projeto e participou da apresentação é: **Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes**. O restante do Pack não foi informado.

- Não afirmar aprovação de produção/capacitação em escala, equipe de produção ativa ou entrega das casas como infraestrutura coletiva.
- Não converter a apresentação restrita em divulgação geral ao Pack.
- E014 deve registrar a resposta/decisão de Reyes conforme o acontecimento canônico, sem inferir autorização de produção em escala.
- E012 permanece ligado ao projeto em andamento; a fronteira de conhecimento é o grupo restrito acima.

Texto recomendado:

> O projeto das casas modulares foi apresentado a Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e aos alunos presentes. O restante do Pack não foi informado. Não há aprovação confirmada de produção/capacitação em escala nem casas entregues como infraestrutura coletiva.

### E019 — Olaria

- A olaria de cinco câmaras foi concluída e está operacional na sessão 034.
- A técnica de fabricação de peças foi transferida ao Pack.
- E019 deve deixar de constar como plano não iniciado e passar a resolvido na sessão 034.
- Não misturar olaria com desidratador ou cogeração: são escopos distintos. O desidratador está relacionado a E016, não ao fechamento de E019.

## 3. Procedimentos e pulso do mundo

- `sistema/pulso_procedimento.md` foi considerado válido; nenhum patch foi identificado para ele.
- O pulso de Reyes está desatualizado quando trata Mara, Elias e Tomas como recrutas a avaliar/supervisionar.
- Atualizar motivação para acompanhar autonomia e resultados das áreas, ajustando prioridades, recursos ou responsabilidades quando necessário.
- Pergunta recomendada: “Ele está satisfeito com a atuação e autonomia de Mara, Elias e Tomas? Há alguma necessidade de ajuste de prioridades, recursos ou responsabilidades?”
- Preservar a liderança estratégica de Reyes, sua confiança com Ryan, a aprovação do Badlands Node v0.1 e a decisão sobre casas modulares, respeitando o estado mais recente documentado.
- O nome legado `recrutas.md` pode permanecer, desde que o conteúdo não os descreva como novatos ou em avaliação.

## 4. Facções, Cutter e consequências

### C15 — E008 / Cutter

- A patrulha associada a Cutter foi destruída em 02/08.
- O reconhecimento do corte do rio seco ocorreu em 04/08, sem entrada, combate, disparos ou raid.
- O debrief foi concluído.
- O destino posterior de Cutter e o estado atual da célula são desconhecidos.
- A observação de 04/08 não comprova vigilância contínua nem permanência atual da célula.
- Não declarar Cutter morto ou vivo no presente sem fonte posterior.
- Não confundir Cutter com Reaper: Reaper foi a liderança da célula da Torre, eliminada em 04/07; Cutter estava associado a outra célula.

Texto recomendado para E008:

> Reconhecimento do corte realizado em 04/08 e debrief com Reyes concluído em 06/08. Sem raid. Destino posterior de Cutter e estado atual da célula não confirmados. Não presumir vigilância contínua.

### Reputação e Heat

- Manter Pack +78, Raffen -50 e BT -35 enquanto não houver delta documentado.
- As sessões 034–036 não produziram delta numérico de reputação.
- Não converter reputação em Heat.
- Manter investigação da BT como possibilidade, sem tratar identificação dos responsáveis ou retaliação como fatos confirmados.
- `faccoes/faccoes_geral.md` deve refletir Raffen -50, não -45, e apontar para o dossiê individual.
- A finalidade de `faccoes/faccoes_geral.md` permanece superficial/referencial; não duplicar o dossiê detalhado.

Texto recomendado para facções gerais:

> A patrulha associada a Cutter foi destruída em 02/08. O acampamento do rio seco foi reconhecido em 04/08, sem combate ou raid. O destino posterior de Cutter e o estado atual da célula são desconhecidos. Ver dossiê `raffen_shiv.md`.

## 5. Estado narrativo de referência — sessão 036 para 037

- Data in-game aproximada: 11/08/2026, tarde; local: tenda no Pack Badlands.
- Ryan e Valkirya estão juntos; residual íntimo alto.
- Semana de despedida em andamento. Partida ao fim da semana é decisão de Ryan, sem cobrança.
- Conversas com Lira (pátio) e Sasha (oficina) ocorreram na manhã de 11/08; residual positivo.
- A conversa sobre a porta de Night City foi privada entre Ryan e Valk. Valk fechou a porta do lado dela; contato de Ryan é dele. Sasha e Lira não ouviram nem conhecem essa conversa.
- Olaria de cinco câmaras concluída e operacional; técnica de peças transferida ao Pack.
- Destilaria em pequena produção experimental inicial de bebida destilada, sob responsabilidade autônoma de Elias; sem volume/rendimento definido e sem dependência da presença de Ryan.
- Canal reserva Kaz/Sparrow existe, ainda não usado. Steel sem contato; sem custo escrito.
- Crew e safehouse em Night City permanecem off-screen; Ryan ainda não ocupou a safehouse. Não narrar/reunir até NOW ser a casa.
- E011 (visita a Doc Moreau/Elisa) permanece pendente para quando Ryan estiver em Night City; não confundir Doc com Stitch.
- Base militar fora de foco. Raid contra Cutter não ocorreu.
- `logs/context_pack_atual.md` é a fonte de verdade da cena L0 e prevalece sobre divergências do board.
- Próxima sessão indicada: 037; não presumir que já ocorreu.

## 6. Rodada atual — comparação documental

### 6.1 `event_queue.md`

A versão integral preparada examinada ainda contém os seguintes estados desatualizados/incompletos:

| Evento | Estado encontrado | Orientação |
|---|---|---|
| E007 | Delegação e progresso descritos de forma genérica | Ajustar: projeto aprovado e responsabilidades delegadas; implementação continua em andamento no status macro, mas componentes instalados/testados e resultados não estão confirmados. Remover qualquer afirmação específica de filtragem/biodigestor em operação. |
| E008 | “A célula permanece no último estado observado” | Corrigir: reconhecimento e debrief concluídos, sem raid; o último estado observado é histórico, não o estado atual. Destino de Cutter e situação da célula desconhecidos; sem vigilância contínua confirmada. |
| E012/E014 | E014 resolvido por “aprovação/apresentação”; E012 fala em revelação geral parcial | Corrigir: Ryan revelou o projeto a Reyes em privado; Reyes decidiu não apresentá-lo ao Pack. E014 resolvido pela resposta/decisão privada; E012 segue em andamento quanto ao projeto, mas a revelação ao Pack não ocorreu. Não há aprovação de produção/capacitação. |
| E019 | Resolvido na sessão 034 | Correto: manter como resolvido, olaria de cinco câmaras concluída e operacional; não incluir desidratador/cogeração. |
| E001/E006 | Investigação possível; retaliação potencial não ativada | Preservar sem elevar possibilidade a fato. |
| E011 | Visita à Doc Moreau pendente | Preservar. |
| E016 | Tutoria Valk + Sasha/Lira em andamento | Preservar conforme estado atual, sem antecipar acontecimentos off-screen. |
| E020 | Ideia não apresentada | Preservar. |

**Resultado:** a versão examinada de `event_queue.md` ainda precisa de correções em E007, E008, E012/E014 e E019. O patch de consequências persistentes não deve ser aplicado isoladamente sem conferir se repete ou contradiz esses estados.

### 6.2 `pack_badlands_faccao.md` — casas modulares

A versão examinada do arquivo de facção do Pack contém afirmações de que produção/capacitação foram aprovadas e que existe um time de produção trabalhando nas casas. Isso conflita com a decisão privada de Reyes esclarecida pelo usuário.

Orientação:
- Remover “produção/capacitação aprovadas”.
- Remover afirmação de time de produção ativo, salvo se houver outro registro independente que confirme essa atividade.
- Registrar apenas que Ryan revelou o projeto a Reyes e que Reyes decidiu não apresentá-lo ao Pack naquele momento.
- Não converter o arquivo de orientação narrativa (`campanha/faccoes/`) em ficha mecânica (`facoes/`); preservar a função de cada caminho.

### 6.3 `projetos_ryan.md` versus `set_lugares_patch_v2.md`

**Comparação dos dois documentos preparada: concluída.** Ambos foram recuperados integralmente.

- `projetos_ryan.md` já registra E019 como concluído na sessão 034 e descreve corretamente as cinco câmaras, a serpentina, o primeiro teste e a transferência da técnica ao Pack. Preservar esse registro.
- O mesmo arquivo ainda contém duas formulações que precisam de correção:
  1. E007 é descrito como “implementação de água e biodigestor em andamento” sem a ressalva de que o estágio técnico não foi confirmado. Manter apenas o status macro “em andamento”, remetendo ao `badlands_node.md` para os limites de evidência.
  2. E012 diz que o protótipo externo está operacional, a modelagem interna avançou e a revelação geral é parcial. A formulação “revelação geral parcial” é incompatível com a decisão privada esclarecida pelo usuário: Ryan revelou o projeto a Reyes; Reyes decidiu não apresentá-lo ao Pack; não houve nova conversa. Remover a ideia de conhecimento parcial do Pack e não declarar produção/capacitação aprovada.
- `set_lugares_patch_v2.md` está correto quanto à tabela de pessoas, olaria, estufa, refinaria e autonomia de Mara/Elias/Tomas.
- **C13 foi atualizado pela decisão posterior da seção 11.3:** registrar pequena produção experimental inicial de bebida destilada sob responsabilidade autônoma de Elias, sem volumes, rendimentos, teor alcoólico ou frequência definidos. Não manter a formulação antiga de “primeiro ciclo ainda sem resultado”.
- Não aplicar `set_lugares_patch.md`; a V2 é a versão escolhida.
- O arquivo oficial `sistema/set_lugares.md` foi recuperado e comparado na rodada de 31/12/2026, conforme seção 11.4. A comparação está concluída; permanecem obrigatórios os ajustes de conteúdo indicados nesta seção e na seção 11.4.

### 6.4 `board_campanha.md`, `arco_ativo_patch.md` e `context_pack_atual_patch.md`

**Nota de versão:** a comparação contra os três arquivos oficiais foi concluída na rodada de 31/12/2026, conforme seção 11.7. A descrição abaixo permanece válida como resumo do conteúdo e dos destinos dos patches.

- `arco_ativo_patch.md` posiciona corretamente a semana de despedida como arco L1 sem resultado predeterminado; não decide quem Ryan visita, quando parte ou quando usa o canal. Preserva Kaz/Sparrow/Steel e a crew de NC fora da cena até gatilho/NOW apropriado.
- `context_pack_atual_patch.md` mantém o NOW em 11/08 à tarde, tenda do Pack, e corrige o boot, a precedência do NORTE e a fronteira F10. A ordem de boot indicada é context pack → fatos duros → vozes → handoff → resumo 036.
- `board_campanha_patch.md` complementa os dois sem tomar o lugar do context pack: missão atual e histórico até sessão 036, NPCs e facções, além de limites para Cutter, Biotechnica, casas e conhecimento privado.
- Os três textos são mutuamente coerentes nos pontos centrais: sessão 036 concluída/037 próxima; semana de despedida; Ryan e Valk de volta ao Pack; conversa da porta de NC privada; Sasha/Lira sem conhecimento dessa conversa; safehouse e crew NC off-screen; E011 pendente; canal reserva não usado; Steel sem contato; Cutter sem raid e destino desconhecido.
- **Correção adicional no board:** a frase “Ryan e Valk estão no Pack até a partida combinada ao fim da semana” deve ser lida/substituída por “Ryan decidiu permanecer mais uma semana; a partida ao fim dela é decisão de Ryan, sem cobrança ou compromisso imposto”. Evitar que “combinada” pareça acordo vinculante.
- A tabela de facções do board pode espelhar Pack aliado, Raffen -50 e BT -35, mas os valores numéricos continuam subordinados a `reputacao.md`.
- Não há base para reabrir E012, presumir conhecimento do Pack ou criar novo plano de decisão de Reyes.

### 6.5 `pulso_geral_pack_badlands.md`, `badlands_node.md` e `pack_badlands_faccao.md`

**Comparação entre os três documentos preparados: concluída.** Há conflitos importantes no estado das casas modulares; o documento do Node é substancialmente consistente.

- `badlands_node.md`: aprovado por Reyes em 03/07; escopo Água + Biodigestor; Mara (água/biologia), Tomas (mecânica), Elias (processamento/destilaria). O documento reconhece que não há relatório técnico recente para afirmar componentes instalados, biodigestor operacional, filtragem concluída, volumes ou rendimentos. Preservar essa cautela.
- `pulso_geral_pack_badlands.md`: autonomia e responsabilidades estão corretas, mas contém afirmações falsas de “produção/capacitação aprovadas” e “divulgação geral parcial” sobre casas modulares, tanto nas instalações/capacidades, catalisadores E012 e histórico de 14/07. Substituir todas por: “Ryan revelou o projeto a Reyes; Reyes decidiu não apresentá-lo ao Pack naquele momento; não houve nova conversa. O Pack não deve ser tratado como conhecedor do projeto.” Remover E012 como catalisador social do Pack até que exista divulgação em jogo.
- O histórico do pulso pode manter a apresentação privada a Reyes em 14/07, mas não pode afirmar aprovação de produção/capacitação nem revelação ao time de produção. Remover qualquer menção a “time de produção” como conhecedor/participante sem fonte independente.
- A frase de 11/08 de que Ryan e Valk permanecem “até a partida combinada” deve ser corrigida para refletir que Ryan escolheu permanecer mais uma semana e a partida é decisão dele, sem cobrança.
- `pack_badlands_faccao.md`: responsabilidades e autonomia estão corretas; a seção de casas modulares ainda afirma produção/capacitação aprovadas. Corrigir a linha de infraestrutura e o histórico de 14/07, registrando apenas a apresentação privada a Reyes e sua decisão de não apresentar ao Pack. Não descrever casas como infraestrutura entregue, produção aprovada ou legado coletivo.
- A ficha preparada pode ser tratada como atualização integral proposta para `facoes/pack_badlands.md`, mas a integração exige preservar o histórico válido do oficial (Condor/Corujas, cerca, viagens, operações) e confrontar as diferenças. O oficial `pack_badlands.md` foi recuperado: ele contém o histórico de divulgação ao time de produção em 11/07, apresentação a Reyes em 14/07 com Valk/Tio/alunos, e aprovação de produção/capacitação. Esses trechos são incompatíveis com a informação canônica atual do usuário e devem ser removidos/corrigidos, não preservados como fatos.
- `recrutas.md` pode continuar como nome de caminho legado; conteúdo e pulso devem tratar os três como responsáveis autônomos, não como recrutas em integração.

## 7. Sequência de integração recomendada

1. `economia.md`: adicionar P008 para o braço de Reaper, sem confundir com P003 e sem tratá-lo como instalado ou parte do loadout de Ryan.
2. `logs/downtime_ryan.md` e `logs/projetos_ryan.md`: registrar a olaria concluída e separar projetos concluídos de pendentes.
3. `sistema/set_lugares.md`: atualizar estados da oficina, estufa, refinaria e destilaria com as responsabilidades corretas.
4. `pulso_do_mundo/pack_badlands/`: corrigir autonomia dos responsáveis e estado do Badlands Node.
5. `event_queue.md` e `consequencias/consequencias_persistentes.md`: harmonizar eventos pendentes e consequências efetivas.
6. `logs/context_pack_atual.md` e `logs/handoff_atual.md`: alinhar NOW, boot e snapshot à sessão 036.
7. `board/arco_ativo.md` e `board/board_campanha.md`: atualizar foco e visão consolidada.
8. `sistema/registro_arquivos.md`: atualizar o mapa documental por último, depois de confirmar destinos e nomes finais.

## 8. Pendências para fechar a Etapa 3.3

Ainda é necessário obter/abrir as versões integrais para comparação textual completa de:
- `projetos_ryan.md` e `set_lugares_patch_v2.md`;
- `consequencias_persistentes_patch.md` e a versão integral de `event_queue.md` lado a lado;
- `board_campanha.md`, `arco_ativo_patch.md` e `context_pack_atual_patch.md`;
- `pack_badlands_faccao.md` em conjunto com `pulso_geral_pack_badlands.md` e `badlands_node.md`.

A Etapa 3.3 **não está concluída**. Este guia registra apenas conclusões sustentadas pelas fontes efetivamente recuperadas nesta rodada; não substitui a comparação dos arquivos ainda indisponíveis.

---

## 9. Auditoria complementar — rodada seguinte (31/12/2026)

### 9.1 `facoes/pack_badlands.md` — conflito de conhecimento e estado organizacional

A versão consultada ainda contém afirmações que não devem seguir para a versão integrada sem correção:

- E014 aparece como “produção/capacitação aprovadas”. Remover essa afirmação. A decisão conhecida é que Reyes recebeu a apresentação privada de Ryan e decidiu não apresentar o projeto ao Pack naquele momento.
- “Time de produção + Tio Gringo no projeto de casas” e o histórico de revelação do projeto ao time de produção não devem ser mantidos como conhecimento/participação confirmados sem uma fonte independente que esclareça quem compunha esse time e o que foi efetivamente compartilhado. O estado canônico informado pelo usuário é: Ryan revelou o projeto a Reyes; Reyes não o apresentou ao Pack.
- A tabela de NPCs ainda descreve Mara como “integração positiva”, Elias como “indicado para destilaria” e Tomas como “sob monitoramento”. Atualizar para membros estabelecidos com autonomia operacional, conforme seção 2.1.
- O bloco “Notas e Pendências” ainda diz que E014 aprovou produção/capacitação e que E012 aguarda anúncio quando Reyes/time julgarem pronto. Substituir pelo estado da seção 2.4; não inventar um processo de aprovação futuro.
- “Recrutas em Node/destilaria/estufa” deve ser removido. São responsáveis estabelecidos, não recrutas.
- A frase de legado técnico que enumera “casas” como legado permanente precisa ser revista: não tratar casas modulares como infraestrutura entregue ao Pack. O projeto não foi apresentado ao Pack e não há autorização de produção confirmada.
- O texto “destilaria (Elias) e estufa (Mara) com autonomia” é compatível em princípio, mas precisa da precisão adicional: destilaria pronta, primeiro ciclo sob responsabilidade de Elias, sem ciclo/lote concluído confirmado.

**Classificação:** atualização integral do arquivo de facção do Pack, desde que a versão preparada correspondente seja confrontada com o oficial antes de substituir. O conteúdo histórico válido (Condor/Corujas, cerca, viagens, operações) deve ser preservado; não reescrever a cronologia sem necessidade.

### 9.2 `reputacao.md` preparado — valores corretos, descrições de NPCs desatualizadas

A versão preparada `reputacao(1).md` confirma corretamente:
- Pack +78, Raffen -50, BT -35;
- sessões 034, 035 e 036 sem delta numérico de reputação;
- histórico da olaria concluída e conversas de despedida na sessão 036.

Entretanto, a tabela de NPCs ainda apresenta:
- Mara como “Recruta / Node”;
- Elias como “Recruta / Destilaria”;
- Tomas como “Recruta / Mecânica” e “monitoramento contínuo”.

**Correção necessária:** usar os textos de responsabilidade e autonomia já definidos na seção 2.1 e no arquivo `reputacao_corrigida.md` entregue anteriormente. Não alterar os valores numéricos.

A nota de Reyes deve explicitar que E014 foi resolvido porque ele conheceu o projeto e decidiu não apresentá-lo ao Pack naquele momento; E012 continua em andamento apenas quanto ao projeto/revelação geral, sem pressupor aprovação de produção.

A nota geral de Raffen pode manter E008 como risco residual/ameaça pendente, mas deve deixar explícito que isso não comprova vigilância ativa ou permanência atual da célula Cutter.

### 9.3 `relacionamentos/faccao_relacionamentos.md` — cabeçalho e estados defasados

A versão consultada está verificada apenas até a sessão 033 e ainda diz “Hop NC 05/08 — ele volta depois”. Isso foi superado pela sessão 036.

**Atualizar:**
- Cabeçalho para verificado até sessão 036 e data real de integração.
- Pack: Ryan e Valk retornaram do hop de Night City; estão na semana de despedida; partida ao fim da semana é decisão de Ryan, sem cobrança. Manter Pack +78 e aliança consolidada.
- Raffen: manter hostilidade residual, mas retirar “camp leste intacto” como estado atual e evitar “vigilância” como atividade contínua. O reconhecimento de 04/08 é histórico; estado atual da célula e destino de Cutter permanecem desconhecidos.
- BT e Arasaka: preservar os estados existentes, sem transformar investigação possível em confirmação.

A tabela relacional “Raffen Shiv | Pack” não deve continuar com status “Vigilância” se isso for entendido como observação contínua. Preferir “Hostilidade residual” ou “Latente”, com nota de que o reconhecimento foi realizado em 04/08 e não houve raid; situação atual desconhecida.

### 9.4 `faccoes/faccoes_geral.md` — reputação e resumo Raffen

A versão consultada ainda apresenta Raffen em -45, enquanto `reputacao.md` registra -50. Corrigir para -50.

Adicionar a nota curta recomendada, sem duplicar o dossiê:

> A patrulha associada a Cutter foi destruída em 02/08. O acampamento do rio seco foi reconhecido em 04/08, sem combate ou raid. O destino posterior de Cutter e o estado atual da célula são desconhecidos. Ver dossiê `raffen_shiv.md`.

Manter a finalidade deste arquivo como registro superficial de facções menores/grupos passageiros. Não expandir aqui a história operacional já coberta por `raffen_shiv.md`.

### 9.5 Relação entre os documentos desta rodada

- `reputacao.md` é a fonte dos números; `faccoes_geral.md` deve espelhar -50, não redefinir a reputação.
- `relacionamentos/faccao_relacionamentos.md` descreve o estado relacional; não deve afirmar vigilância ativa com base apenas no reconhecimento de 04/08.
- `facoes/pack_badlands.md` é a ficha/referência do Pack; não deve contradizer os estados de E012/E014, nem tratar os responsáveis operacionais como recrutas.
- `campanha/faccoes/` continua sendo orientação narrativa, não substitui nem deve ser fundida com as fichas em `facoes/`.

### 9.6 Limitações ainda abertas

Nesta rodada, os conteúdos integrais recuperados permitiram auditar `event_queue.md`, `facoes/pack_badlands.md`, `reputacao.md`, `relacionamentos/faccao_relacionamentos.md` e `faccoes/faccoes_geral.md`.

**Nota de versão:** esta lista de limitações é histórica e foi superada pela auditoria da branch registrada na seção 11. Os cinco arquivos-base então indisponíveis foram recuperados e comparados na rodada de 31/12/2026. Não usar esta subseção como status atual.


---

## 10. Fechamento da comparação dos planos — rodada de 31/12/2026

### 10.1 `consequencias_persistentes_patch.md`

**Classificação:** patch incremental; não substitui o histórico oficial.

A proposta está coerente com as sessões 034–036: preservar o histórico até 06/08, acrescentar a olaria de cinco câmaras e a semana de despedida, atualizar o cabeçalho para verificado até 036 e registrar ausência de delta em reputação, Heat, facções e economia. Reaper e Cutter estão corretamente distinguidos; E015 está resolvido; E001 e E006 permanecem separados.

**Ajuste obrigatório de F10:** o trecho sobre o esclarecimento da porta de Night City deve dizer expressamente que a conversa foi privada entre Ryan e Valk. Sasha e Lira não ouviram nem conhecem seu conteúdo. As conversas individuais de despedida não lhes dão esse conhecimento. Não transformar o registro histórico da consequência em conhecimento coletivo do Pack.

A versão oficial `consequencias/consequencias_persistentes.md` foi recuperada e comparada na rodada registrada na seção 11.7. A classificação permanece patch incremental; a comparação está concluída. Aplicar preservando o histórico e respeitando as correções de F10 descritas nesta seção e na seção 11.7.

### 10.2 `event_queue.md` — correções exatas adicionais

A versão oficial recuperada contém E007, E008 e E012/E014 em formulações que precisam de ajuste; E019 já aparece corretamente resolvido na versão atual.

- **E007:** manter “em andamento” apenas como status macro do projeto. Trocar “implementação delegada e vinha avançando com autonomia” por “responsabilidades delegadas; estágio técnico da implementação não confirmado no registro atual; consultar `badlands_node.md` antes de narrar avanço”.
- **E008:** remover “a célula permanece no último estado observado”. O reconhecimento de 04/08 é histórico; não estabelece estado atual nem vigilância contínua. Usar “reconhecimento e debrief concluídos, sem raid; destino posterior de Cutter e estado atual da célula desconhecidos”.
- **E012:** remover “revelação ao Pack geral continua parcial” e qualquer formulação que implique conhecimento geral. Usar “Ryan revelou o projeto a Reyes em conversa privada; Reyes decidiu não apresentá-lo ao Pack naquele momento; não houve nova conversa. O Pack não deve ser tratado como conhecedor do projeto”.
- **E014:** manter resolvido, mas corrigir o resultado: “Reyes recebeu a apresentação privada de Ryan e decidiu não apresentar o projeto ao Pack naquele momento”. Não usar “aprovação/apresentação do protótipo” como sinônimo de aprovação de produção/capacitação.
- **E019:** manter resolvido na sessão 034, cinco câmaras, primeiro teste concluído e técnica entregue ao Pack. Não incluir desidratador/cogeração.

### 10.3 `logs/projetos_ryan.md`

**Classificação:** atualização pontual do arquivo de projetos, não substituição integral.

- E019 está correto e concluído; preservar a descrição detalhada e a referência ao downtime.
- E007 deve remeter ao `badlands_node.md` para impedir que “em andamento” seja interpretado como componente instalado/testado.
- E012 deve registrar a apresentação privada a Reyes e a decisão de não divulgar ao Pack; remover “revelação geral ainda parcial” e não presumir modelagem interna ou produção aprovada sem evidência compatível.
- E020 permanece conceito não apresentado; torre HMG permanece ideia sem execução.

### 10.4 `set_lugares_patch_v2.md`

**Classificação:** patch incremental; usar exclusivamente V2.

- Tabela “Onde achar”: tags de Mara, Elias e Tomas são compatíveis com suas áreas e com o mapa de responsabilidades.
- Cartão da oficina: atualização da olaria está correta; cinco câmaras, operacional desde 034, instalação coletiva e sem dependência de Ryan.
- Estufa: Mara responde por cultivo/hidroponia/ciclo biológico/água; Tomas só apoio mecânico. Não afirmar colheita ou rendimento sem pulso.
- Refinaria: Elias responde por processamento químico; Tomas por suporte mecânico/manutenção/logística.
- Destilaria: aplicar o estado posterior aprovado na seção 11.3 — pequena produção experimental inicial de bebida destilada sob responsabilidade de Elias, sem quantidades ou rendimentos definidos.
- O oficial `sistema/set_lugares.md` não foi recuperado; validar os pontos de inserção e a tabela existente antes de aplicar. `set_lugares_patch.md` é obsoleto e não deve ser aplicado.

### 10.5 `board_campanha_patch.md`, `arco_ativo_patch.md` e `context_pack_atual_patch.md`

**Classificação:** três patches incrementais independentes, com precedência explícita do context pack para NOW/L0.

- O `board_campanha_patch.md` preserva pistas e história, atualiza missão, NPCs e facções. Aplicar sem substituir o histórico que o patch manda manter. Corrigir “partida combinada” para decisão voluntária de Ryan, sem obrigação.
- O `arco_ativo_patch.md` substitui a seção L1 e a agenda, atualiza estado emocional e referências. Preservar as regras estruturais das seções 0–2 e 7.1. As batidas são possibilidades, não uma sequência obrigatória.
- O `context_pack_atual_patch.md` altera quatro trechos: boot, precedência do NORTE, fronteira de conhecimento F10 e abertura sugerida da sessão 037. Não eliminar redundâncias/regras do MOTOR ou Boca; o patch expressamente não autoriza essa limpeza.
- Os textos dos três patches são coerentes entre si. A validação textual contra os arquivos oficiais está bloqueada porque os três arquivos-base não foram recuperados integralmente.

### 10.6 `pulso_geral_pack_badlands.md`, `badlands_node.md` e `pack_badlands_faccao.md`

**Classificação:** atualizações integrais propostas para os documentos de estado do Pack/Node, sujeitas à comparação final com os arquivos oficiais e à correção dos conflitos abaixo.

- `badlands_node.md` é consistente com a evidência disponível: aprovação em 03/07, escopo Água + Biodigestor, papéis delegados e ausência de confirmação técnica de componentes operacionais, volumes ou rendimentos.
- `pulso_geral_pack_badlands.md` precisa corrigir a seção de casas modulares em três lugares: capacidades/instalações, catalisador E012 e histórico de 14/07. Remover aprovação de produção/capacitação e divulgação parcial; Reyes decidiu não apresentar o projeto ao Pack.
- `pack_badlands_faccao.md` precisa corrigir a linha de infraestrutura E012 e o histórico de 14/07 pelo mesmo motivo. Não declarar time de produção, produção aprovada ou casas como infraestrutura entregue ao Pack.
- O arquivo oficial `facoes/pack_badlands.md` foi comparado. Ele contém a mesma divergência: time de produção informado em 11/07, apresentação formal a Reyes com Valk/Tio/alunos em 14/07 e produção/capacitação aprovadas. Esses fatos documentais antigos não prevalecem sobre a correção canônica explícita do usuário; removê-los ou reescrevê-los como apresentação privada a Reyes e decisão de não divulgação.
- Atualizar também a frase do pulso que diz que Ryan e Valk ficam no Pack até “partida combinada”: a permanência adicional foi decisão de Ryan; a saída ao fim da semana não é obrigação nem compromisso imposto.
- As responsabilidades de Mara, Elias e Tomas e a autonomia do Pack estão coerentes. O nome legado `recrutas.md` pode permanecer, sem linguagem de integração ou avaliação.

### 10.7 `reyes.md` e rastros de reputação — registro histórico superado

**Atenção: o conteúdo abaixo está obsoleto quanto à fronteira de conhecimento das casas modulares.** A seção 11.2 e a seção 12.1 prevalecem: o grupo que conhece o projeto é Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes; o restante do Pack não foi informado. Não usar a recomendação antiga abaixo que restringe o conhecimento a Ryan e Reyes. A auditoria posterior revelou a seguinte divergência documental, cuja correção deve seguir a lista canônica atual:

- O arquivo registra que, em 14/07, Reyes ouviu uma apresentação do protótipo feita por Valk, Tio Gringo e alunos, e que ainda não havia comunicado sua resposta em 15/07.
- O mesmo documento mantém E014 como “decisão sobre habitação modular pendente” e descreve Reyes como tendo ouvido o protótipo junto a Tio/mentor.
- Isso conflita com a informação canônica explícita do usuário: Ryan revelou o projeto a Reyes; Reyes decidiu não apresentá-lo ao Pack naquele momento; os dois não voltaram a conversar sobre o assunto.

**Correção recomendada em `pulso_do_mundo/pack_badlands/reyes.md`:**

> **Casas modulares (E014/E012):** Ryan apresentou o projeto diretamente a Reyes. Reyes decidiu não apresentá-lo ao Pack naquele momento. Não houve nova conversa sobre o assunto. O projeto permanece restrito a Ryan e Reyes; não presumir que Valk, Tio Gringo, alunos ou o Pack conheçam os detalhes, salvo se outra cena independente estabelecer isso.

- Atualizar a relação de Reyes com Ryan para retirar “decisão pendente” e registrar E014 como resolvido pela decisão privada de não divulgação.
- Não manter “Valk + Tio Gringo + alunos” como apresentadores/participantes dessa revelação, nem inferir que receberam os detalhes.
- A proposta preparada de reputação registra “11–14/07: protótipo + apresentação a Reyes | Reyes/Tio Gringo/time +3–5”. Essa atribuição coletiva não é sustentada pela informação canônica atual. Não alterar automaticamente os valores individuais ou faccionais; retirar/reescrever a justificativa coletiva e verificar se existe outro acontecimento independente que sustente os deltas atribuídos a Tio/time. Sem fonte independente, não atribuir ganho de reputação por essa apresentação.
- Revisar também `relacionamentos/faccao_relacionamentos.md` e qualquer nota de NPC que atribua a Valk, Tio ou alunos conhecimento/participação no projeto. Manter apenas o que cada um efetivamente presenciou ou recebeu por relato.

### 10.8 Estado final da auditoria

| Grupo | Resultado |
|---|---|
| `projetos_ryan.md` × `set_lugares_patch_v2.md` | Comparação concluída; C13 e E012/E007 exigem correção textual. |
| `consequencias_persistentes_patch.md` | Lógica validada; comparação com oficial bloqueada pela ausência do arquivo-base integral. |
| `event_queue.md` | Oficial lido; E007, E008, E012/E014 precisam correção; E019 correto. |
| `board_campanha_patch.md` × `arco_ativo_patch.md` × `context_pack_atual_patch.md` | Coerência interna concluída; validação contra oficiais bloqueada. |
| `pulso_geral_pack_badlands.md` × `badlands_node.md` × `pack_badlands_faccao.md` | Comparação concluída; conflitos E012 e frase de partida identificados. |
| `facoes/pack_badlands.md` oficial | Lido; histórico antigo sobre casas contradiz a decisão canônica atual e deve ser corrigido. |

**Conclusão histórica, superada pela seção 11:** os cinco arquivos-base foram recuperados e comparados na rodada de 31/12/2026. A integração técnica continua não executada; este documento orienta a integração manual pelo usuário.

---

## 11. Auditoria da branch atual — rodada de 31/12/2026

### 11.1 Identificação da versão consultada

- **Repositório:** `Klaillton/Cyberpunk`
- **Branch:** `feature/linha-estavel`
- **Commit consultado:** `436fee9fc2623bdf14c802e79c044fb3e012a3e5`
- **Commit:** merge do PR #36, “Auditoria de narração entra em staging”, em 31/12/2026 às 18:51 UTC.
- **Árvore:** `plans/` agora está presente na branch. Foram encontrados os planos e patches que antes não estavam acessíveis. Os arquivos continuam sendo materiais de staging; sua presença na branch não significa integração nos destinos oficiais.

**Correção de status da auditoria anterior:** as cinco comparações que estavam bloqueadas por falta de acesso aos arquivos-base agora podem ser feitas. Foram lidos nesta rodada `sistema/set_lugares.md`, `consequencias/consequencias_persistentes.md`, `board/board_campanha.md`, `board/arco_ativo.md` e `logs/context_pack_atual.md`, além dos planos correspondentes.

### 11.2 Correção canônica — casas modulares (substitui integralmente a seção 10.7 anterior)

A seção 10.7 anterior deste guia está **obsoleta e incorreta**. Ela restringia o conhecimento do projeto a Ryan e Reyes. A informação canônica atual é:

- **Conhecem o projeto e participaram da apresentação:** Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes.
- **O restante do Pack não foi informado:** o segredo foi preservado fora desse grupo.
- Não existe base para afirmar que produção/capacitação em escala foram aprovadas, que há uma equipe de produção ativa ou que as casas foram entregues como infraestrutura coletiva.
- Não transformar a apresentação aos participantes em divulgação geral ao Pack.

Aplicar esta correção, sem ampliar ou reduzir o grupo, em `event_queue.md`, `logs/projetos_ryan.md`, `pulso_geral_pack_badlands.md`, `facoes/pack_badlands.md`, `reputacao.md`, `relacionamentos/faccao_relacionamentos.md`, `pulso_do_mundo/pack_badlands/reyes.md`, `fichas/npc/reyes.md`, `campanha/cronologia_campanha.md`, `board/board_campanha.md` e `logs/context_pack_atual.md`, conforme o assunto de cada documento.

**E012/E014:** E014 deve registrar a resposta/decisão de Reyes conforme o acontecimento canônico, sem transformar isso em autorização de produção em escala. E012 permanece como projeto em andamento, mas o estado de conhecimento deve indicar o grupo restrito acima — não “revelação geral parcial” sem qualificação.

### 11.3 Produção inicial do Pack — decisão aprovada pelo usuário

A proposta de mostrar resultados modestos foi aprovada. Ela passa a orientar a integração, mas não deve ser retrodatada para uma sessão específica nem convertida em números inventados.

- **Elias / destilaria:** começou a obter uma pequena produção experimental de bebida destilada. Não fixar litros, rendimento, teor alcoólico, lote comercial ou frequência.
- **Elias / refinaria:** processamento inicial em pequena escala, sem especificar produto, volume ou rendimento até existir registro.
- **Mara / estufa:** cultivos estabelecidos e primeiras colheitas pequenas, com contribuição parcial à alimentação do Pack. Não inventar culturas, peso ou frequência.
- **Mara / água e ciclo biológico:** rotina e melhorias graduais podem aparecer, mas isso não prova que o módulo de filtragem ou o biodigestor do Badlands Node estejam concluídos ou operacionais.
- **Tomas:** manutenção preventiva e suporte mecânico contínuos; pode haver melhoria gradual de disponibilidade operacional, sem inventar equipamentos recuperados ou resultados técnicos específicos.

Cerveja é produto de fermentação, não da destilação. Se for introduzida cerveja, registrá-la como processo fermentativo separado. A primeira produção atribuída à destilaria deve ser bebida destilada.

A passagem de tempo in-game não deve ser tratada como contabilidade rígida. O narrador pode representar evolução gradual e resultados cotidianos coerentes com as responsabilidades delegadas. Não criar rolagens retroativas nem atribuir os resultados a dias/sessões anteriores sem registro.

### 11.4 `sistema/set_lugares.md` × `set_lugares_patch_v2.md`

**Classificação:** patch incremental. Usar somente V2; não aplicar a versão sem sufixo.

O arquivo oficial ainda diz que a olaria E019 não está montada. Isso contradiz a sessão 034 e o próprio estado de `logs/projetos_ryan.md` preparado. O patch V2 contém uma linha antiga dizendo que a olaria não está montada e, mais abaixo, o estado correto de cinco câmaras operacionais. Remover a linha antiga e manter o cartão atualizado.

A V2 também usa “destilaria em operação” sem explicitar o estágio produtivo. Ajustar para refletir o resultado aprovado: instalação pronta e pequena produção experimental inicial de bebida destilada sob responsabilidade de Elias, sem quantidade ou rendimento definidos.

Os cartões da estufa e da refinaria podem registrar operação cotidiana autônoma, mas os resultados devem ser descritos com o nível de detalhe da seção 11.3. Não usar a operação dessas instalações como prova de conclusão do Badlands Node.

### 11.5 `event_queue.md` e `logs/projetos_ryan.md`

**`plans/event_queue.md` — substituição integral proposta, com correções antes de integrar:**

- E007: remover a frase de que filtragem/biodigestor “vinham avançando” como fato técnico. Manter o status macro “em andamento”, com referência ao `badlands_node.md` e sem declarar componentes instalados/testados.
- E008: remover “a célula permanece no último estado observado”. O reconhecimento de 04/08 e o debrief são históricos; não provam estado atual, vigilância contínua ou destino de Cutter.
- E012/E014: corrigir conforme a seção 11.2. Não registrar aprovação de produção/capacitação em escala.
- E019: manter concluído na sessão 034, cinco câmaras, primeiro teste e técnica transferida ao Pack.
- E001/E006/E011/E016/E017/E018/E020: preservar a separação de estados e gatilhos, sem converter possibilidades em fatos.

**`plans/projetos_ryan.md` — atualização integral proposta:**

- E019 está corretamente concluído; preservar o detalhe e a referência ao downtime.
- E007 deve remeter ao estado específico do `badlands_node.md`; “em andamento” não comprova instalação ou teste.
- E012 deve usar a fronteira de conhecimento da seção 11.2.
- E020 continua conceito não apresentado; a torre HMG continua ideia sem execução.

### 11.6 Badlands Node e documentos operacionais do Pack

**`plans/badlands_node.md`:** documento novo, mas exige correção em §3. A frase que atribui à fila filtragem e biodigestor “em progresso” não deve ser apresentada como confirmação técnica. O documento já reconhece que não há relatório recente; manter essa cautela e remover a contradição. A aprovação, o escopo e as responsabilidades delegadas são fatos; a conclusão de componentes não é.

**`plans/pulso_geral_pack_badlands.md`:** substituição integral proposta, mas não pronta. Corrigir casas modulares nos blocos de capacidades, catalisadores e histórico, conforme seção 11.2. Corrigir a frase “partida combinada” para decisão voluntária de Ryan. Acrescentar os resultados modestos da seção 11.3 como estado de evolução gradual, sem data ou números inventados. Preservar a distinção entre resultado de produção e conclusão técnica do Node.

**`plans/recrutas_pack_badlands.md`:** substituição integral proposta. O conteúdo de autonomia e divisão de responsabilidades está correto. Atualizar o estado de Mara/Elias/Tomas conforme seção 11.3; o nome legado `recrutas.md` pode permanecer, desde que a abertura não os classifique como novatos ou candidatos.

**`plans/pack_badlands_faccao.md`:** substituição integral proposta, mas contém afirmações erradas sobre casas modulares: “produção/capacitação aprovadas” e “divulgação ampla parcial”. Corrigir pela seção 11.2. Atualizar a linha da destilaria para pequena produção experimental inicial e preservar a olaria concluída. A ficha deve continuar descrevendo capacidades gerais, não quantidades de estoque.

### 11.7 Patches de continuidade — comparação com os arquivos oficiais

**`board_campanha_patch.md` → `board/board_campanha.md`:** patch incremental apropriado. O oficial está atrasado: cabeçalho situa a cena em 10/08, mas “Última atualização” diz 06/08/sessão 033; mantém “7 visíveis em 04/08” como situação atual da célula Cutter. Aplicar a atualização histórica até 036, removendo a inferência de estado atual da célula. Corrigir casas modulares pela seção 11.2 e manter a partida como decisão de Ryan, sem compromisso imposto.

**`arco_ativo_patch.md` → `board/arco_ativo.md`:** patch incremental apropriado. O oficial ainda indica sessão vigente 034/próxima 035 e contém a frase “camp leste ainda lá”. O patch corrige o estado para sessão 036 concluída/037 próxima e a semana de despedida. Preservar as regras estruturais e o protocolo off-screen/F10. Corrigir qualquer referência a casas modulares que implique divulgação geral.

**`context_pack_atual_patch.md` → `logs/context_pack_atual.md`:** patch incremental apropriado. O oficial já está em 11/08, sessão 036, e já contém regras F10; portanto, não substituir o arquivo inteiro. Aplicar apenas os trechos indicados pelo patch, verificando que não se duplique a regra F10. Corrigir o estado F11 para nomear o grupo que conhece o projeto conforme seção 11.2. Atualizar a abertura e os resultados modestos do Pack sem transformar o context pack em log de produção detalhado.

**`consequencias_persistentes_patch.md` → `consequencias/consequencias_persistentes.md`:** patch incremental apropriado. O oficial está verificado apenas até 033. Acrescentar 034–036 preservando o histórico anterior. O texto precisa deixar explícito que a conversa sobre a porta de Night City foi privada entre Ryan e Valk; Sasha e Lira não ouviram nem conhecem esse conteúdo. A atualização não deve transformar a apresentação restrita das casas em divulgação ao Pack.

**`handoff_atual_patch.md` → `logs/handoff_atual.md`:** patch incremental curto. O oficial já está em sessão 036, mas a linha Cutter “Vigilância se precisar” é ambígua. Substituir pela formulação que confirma reconhecimento/debrief concluídos, sem raid, sem vigilância contínua confirmada e sem destino posterior conhecido.

### 11.8 Reputação, Heat e relacionamentos

**`plans/reputacao.md`:** os valores numéricos preparados (+78 Pack, -50 Raffen, -35 BT) correspondem aos valores oficiais e devem ser preservados. Os rótulos de Mara/Elias/Tomas estão corrigidos para responsáveis operacionais. Corrigir, porém, a nota de Reyes/E012: não dizer que E012 “ainda contém a revelação geral das casas”. A seção histórica de 11–14/07 também precisa deixar de atribuir ganho coletivo à apresentação se não houver fonte independente que sustente esse delta. Não alterar números sem evidência.

**`plans/heat.md`:** mantém Heat Global MÉDIA e não registra delta em 034–036; isso é compatível com os registros consultados. Ajustar E008 para “hostilidade/risco residual, sem vigilância contínua confirmada”, evitando que “vigilância residual” seja lida como observação ativa permanente.

**`plans/faccao_relacionamentos.md`:** a proposta ainda tem cabeçalho “verificado até 033”, E008 como vigilância e a relação Raffen/Pack com status “Vigilância”. Atualizar para sessão 036, manter Pack aliado, BT latente e Raffen hostil residual. Não afirmar vigilância ativa, camp intacto ou estado atual da célula. Corrigir as casas modulares conforme seção 11.2.

### 11.9 `reyes.md`, ficha do Pack e cronologia — fontes oficiais ainda contraditórias

**Nota posterior.** “Ainda”, nesta subseção e na 11.10, descreve a leitura de 31/12/2026. O registro do que foi aplicado está na seção 13. Estas frases não reabrem os arquivos.

- `pulso_do_mundo/pack_badlands/reyes.md` ainda descreve avaliação de recrutas, decisão de casas pendente e apresentação por Valk/Tio/alunos. Corrigir para autonomia atual dos três responsáveis e para o estado das casas da seção 11.2.
- `fichas/npc/reyes.md` também registra Valk/Tio/alunos como apresentadores e aprovação de produção/capacitação. Corrigir a lista de participantes para o grupo canônico exato e remover aprovação em escala.
- `facoes/pack_badlands.md` oficial ainda classifica Mara/Elias/Tomas como integração positiva/recrutas e registra E014 como produção/capacitação aprovadas. Substituir pela ficha preparada corrigida, após conferir referências e preservar histórico que não conflite.
- `campanha/cronologia_campanha.md` contém a divulgação ao time de produção em 11/07 e a apresentação a Reyes em 14/07 como acontecimentos coletivos. Reescrever a passagem para refletir quem efetivamente participou e que o restante do Pack não foi informado. Não apagar a cronologia válida dos projetos de casas, Condor/Corujas ou Node.

### 11.10 Auditoria administrativa de `plans/`

- `plans/README.md` não lista todos os materiais atuais de `plans/`; seu índice está incompleto e precisa ser atualizado após a integração real.
- `plans/guia_integracao_atualizado.md` afirma que há 16 substituições integrais, 8 patches, 1 novo documento, 1 patch obsoleto e 19 itens de referência/pendentes. A soma é 45, não 37. Corrigir a contagem e conferir a classificação individual dos 37 arquivos existentes.
- Não assumir que todo arquivo chamado `*_patch.md` é aplicável sem ajustes, nem que todo arquivo de estado preparado é substituição integral. O conteúdo e o destino devem ser confirmados individualmente.
- O relatório `relatorio_auditoria_cyberpunk_red_linha_estavel.md` contém recomendações amplas sobre regras e arquitetura. Não aplicar em bloco durante esta integração narrativa; abrir auditoria própria por prioridade e validar cada regra contra a fonte normativa.
- Planos `folded`, `cancelled` ou já consolidados permanecem como referência histórica; não copiar de novo para os destinos oficiais.

### 11.11 Estado da auditoria após a leitura da branch

| Grupo | Resultado atual |
|---|---|
| `set_lugares_patch_v2.md` × `sistema/set_lugares.md` | Comparação concluída; corrigir linha antiga da olaria e estado da destilaria conforme seção 11.3. |
| `consequencias_persistentes_patch.md` × oficial | Comparação concluída; patch incremental, preservar histórico e reforçar F10. |
| `board_campanha_patch.md` × oficial | Comparação concluída; patch incremental; oficial atrasado e estado Cutter precisa ser neutralizado. |
| `arco_ativo_patch.md` × oficial | Comparação concluída; patch incremental; atualizar sessão 036/037 e remover estado atual presumido de Cutter. |
| `context_pack_atual_patch.md` × oficial | Comparação concluída; patch incremental; preservar F10 existente e corrigir casas/resultados Pack. |
| `event_queue.md` preparado × oficial | Comparação concluída; corrigir E007, E008, E012/E014; preservar E019 e demais estados válidos. |
| `projetos_ryan.md` preparado × oficial | Comparação concluída; E019 correto no preparado; corrigir E007/E012. |
| Documentos do Pack | Comparação concluída; autonomia correta, casas modulares e produção inicial precisam das correções desta seção. |
| Reputação / Heat / relacionamentos | Comparação concluída; valores numéricos preservados; corrigir semântica de E008 e casas. |
| `reyes.md`, ficha Reyes e cronologia | Conflitos oficiais identificados; correção necessária para participantes, sigilo e autonomia. |
| Inventário de `plans/` | Revisar contagem e índice; não integrar planos folded/cancelled novamente. |

**Conclusão:** a leitura dos arquivos-base e dos materiais de staging da branch está concluída para os grupos listados. A integração ainda não foi executada. O próximo produto de trabalho é a versão final do guia, com as correções textuais consolidadas; nenhum arquivo oficial deve ser alterado pelo assistente.

**Nota posterior.** A frase “a integração ainda não foi executada” é o registro desta conclusão, em 31/12/2026. O que entrou depois está na seção 13. Para inventário e referências, prevalecem as seções 13.10 e 13.11.

---

## 12. Consolidação final — ordem de precedência e plano de execução manual

Esta seção consolida as decisões da auditoria até o commit `436fee9fc2623bdf14c802e79c044fb3e012a3e5`, consultado em 31/12/2026. Em caso de divergência com seções anteriores, **esta seção e a seção 11 prevalecem**. As seções anteriores preservam o histórico da auditoria, mas não devem ser interpretadas como instruções atuais quando contradisserem as correções abaixo.

**Nota posterior.** O imperativo das seções 1 a 12 registra a leitura de 31/12/2026. Não é ordem para refazer o que a seção 13 marca como aplicado. As decisões de casas, autonomia, Node, Cutter/E008, F10, reputação, Heat e produção continuam as da seção 12.1 e da seção 13.3. Para inventário e referências, prevalecem as seções 13.10 e 13.11. A contagem atual válida é de 37 nomes no commit. `adds_lena_.md` está no `.gitignore` e fora do Git. A conferência mais recente está na seção 13.11. A seção 12.4 continua aberta.

### 12.1 Correções que substituem instruções antigas

1. **Casas modulares:** prevalece a lista exata da seção 11.2: Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e alunos presentes. O restante do Pack não foi informado. Não existe aprovação de produção/capacitação em escala, equipe ativa de produção ou entrega de casas como infraestrutura coletiva. Ficam substituídas as passagens antigas das seções 2.4, 6, 9 e 10 que restringiam o conhecimento a Ryan/Reyes ou atribuíam apresentação apenas a Reyes.
2. **Produção do Pack:** prevalece a seção 11.3. Elias já apresenta pequena produção experimental inicial de bebida destilada; a refinaria tem processamento inicial em pequena escala; Mara tem cultivos estabelecidos e primeiras colheitas pequenas; Tomas mantém manutenção preventiva e suporte mecânico. Não inventar quantidades, produtos específicos, rendimento, lotes ou datas. Cerveja é fermentação separada.
3. **Tempo in-game:** representar evolução gradual e cotidiana de forma conversacional. Não exigir contabilidade rígida de dias nem bloquear progresso coerente por falta de uma data exata. Não retrodatá-lo para sessão específica nem criar rolagens retroativas.
4. **Badlands Node:** aprovação, escopo, delegação e materiais são fatos; não há confirmação de conclusão/instalação/teste dos componentes de filtragem ou biodigestor. A produção modesta de Elias/Mara não prova conclusão do Node.
5. **Cutter/E008:** patrulha destruída em 02/08; reconhecimento em 04/08; debrief concluído; sem raid. Destino posterior de Cutter e estado atual da célula são desconhecidos. Não afirmar vigilância contínua, permanência do acampamento ou status de vida/morte.
6. **F10:** a conversa sobre a porta de Night City foi privada entre Ryan e Valk. Sasha e Lira não ouviram nem conhecem essa conversa. Essa fronteira é distinta da apresentação das casas modulares.
7. **Partida:** Ryan decidiu permanecer mais uma semana; eventual partida ao fim dela é decisão dele, sem cobrança ou compromisso imposto pelo Pack.
8. **Reputação:** manter Pack +78, Raffen -50 e BT -35. Sessões 034–036 sem delta numérico documentado. Não ajustar números por inferência.

### 12.2 Matriz consolidada de destinos e tipo de integração

| Material em `plans/` | Destino oficial | Classificação final | Ação manual / ressalva |
|---|---|---|---|
| `set_lugares_patch_v2.md` | `sistema/set_lugares.md` | Patch incremental | Usar somente V2; remover linha antiga que diz que a olaria não está montada; atualizar destilaria conforme 11.3. |
| `set_lugares_patch.md` | — | Obsoleto/substituído | Não aplicar. |
| `event_queue.md` | `event_queue.md` | Substituição integral proposta | Corrigir E007, E008, E012/E014; preservar E019 e demais estados válidos. |
| `projetos_ryan.md` | `logs/projetos_ryan.md` | Atualização integral proposta | Corrigir E007/E012; preservar E019 concluído e detalhes válidos. |
| `badlands_node.md` | `pulso_do_mundo/pack_badlands/badlands_node.md` | Novo documento | Corrigir frase de §3 que sugere progresso técnico confirmado; manter status de componentes não confirmado. |
| `pulso_geral_pack_badlands.md` | `pulso_do_mundo/pack_badlands/pulso_geral_pack_badlands.md` | Substituição integral proposta | Corrigir casas, frase de partida e acrescentar resultados modestos aprovados sem números. |
| `recrutas_pack_badlands.md` | `pulso_do_mundo/pack_badlands/recrutas.md` | Substituição integral proposta | Preservar nome legado do destino; tratar Mara/Elias/Tomas como responsáveis autônomos, não recrutas. |
| `pack_badlands_faccao.md` | `facoes/pack_badlands.md` | Atualização integral proposta | Preservar histórico válido de Condor/Corujas, cerca, viagens e operações; corrigir casas e autonomia. |
| `consequencias_persistentes_patch.md` | `consequencias/consequencias_persistentes.md` | Patch incremental | Acrescentar sessões 034–036 sem apagar histórico; explicitar F10 Ryan/Valk. |
| `board_campanha_patch.md` | `board/board_campanha.md` | Patch incremental | Atualizar até sessão 036; neutralizar estado atual presumido de Cutter e corrigir casas/partida. |
| `arco_ativo_patch.md` | `board/arco_ativo.md` | Patch incremental | Atualizar sessão 036/037; preservar regras estruturais e F10/off-screen. |
| `context_pack_atual_patch.md` | `logs/context_pack_atual.md` | Patch incremental | Aplicar apenas trechos indicados; preservar F10 existente sem duplicação; corrigir F11. |
| `handoff_atual_patch.md` | `logs/handoff_atual.md` | Patch incremental curto | Corrigir Cutter para reconhecimento/debrief concluídos, sem raid ou vigilância contínua confirmada. |
| `reputacao.md` | `reputacao.md` | Substituição/atualização integral proposta | Preservar +78/-50/-35; corrigir rótulos de NPCs e justificativas de casas sem inventar deltas. |
| `heat.md` | `heat.md` | Substituição/atualização integral proposta | Preservar Heat Global MÉDIA e ausência de delta 034–036; corrigir semântica de E008. |
| `faccao_relacionamentos.md` | `relacionamentos/faccao_relacionamentos.md` | Substituição/atualização integral proposta | Atualizar até 036; Pack aliado, BT latente, Raffen hostil residual; sem vigilância ativa presumida. |
| `board_campanha_patch.md` + `arco_ativo_patch.md` + `context_pack_atual_patch.md` | Três destinos distintos acima | Não fundir | Aplicar cada patch apenas no seu destino; context pack prevalece para NOW/L0. |
| `relatorio_auditoria_cyberpunk_red_linha_estavel.md` | — | Referência para auditoria separada | Não aplicar recomendações em bloco nesta integração narrativa; validar cada proposta contra fonte normativa. |

**Atenção ao inventário:** a matriz acima lista os materiais cuja classificação e destino foram identificados nesta auditoria, mas não substitui a conferência item a item dos 37 arquivos existentes em `plans/`. O `plans/README.md` está incompleto e a contagem declarada em `plans/guia_integracao_atualizado.md` soma 45, não 37. Antes de limpar staging, conferir os 37 nomes reais, marcar cada um como integrado, referência, histórico, folded/cancelled, obsoleto ou pendente e corrigir README/contagem. Não apagar materiais históricos só porque não serão copiados.

**Nota posterior.** Este parágrafo e a coluna “Ação manual” são o plano de 31/12/2026. O nome proposto `pulso_geral_pack_badlands.md` não foi criado; o destino aplicado está em `pulso_geral.md`, na seção 13.4. A contagem de 37 deste parágrafo é a conta daquele dia, antes de separar `adds_lena_.md`. O número coincide com a conta atual, mas não é a mesma lista. A lista válida é a de 37 nomes no commit, nas seções 13.10 e 13.11. `adds_lena_.md` está no `.gitignore` e fora do Git. Preparados não se copiam por cima dos oficiais.

### 12.3 Ordem recomendada para o usuário executar a integração

1. Corrigir e integrar primeiro os estados de base do Pack e dos projetos: `sistema/set_lugares.md`, `logs/projetos_ryan.md`, `event_queue.md` e o novo `badlands_node.md`.
2. Integrar os documentos de estado do Pack: pulso geral, responsabilidades legadas (`recrutas.md`) e ficha `facoes/pack_badlands.md`, aplicando a mesma fronteira de conhecimento das casas e a autonomia operacional.
3. Integrar reputação, Heat e relacionamentos, conferindo que os números permaneçam +78/-50/-35 e que E008 não seja descrito como vigilância ativa.
4. Aplicar os patches de continuidade: consequências persistentes, board, arco ativo, context pack e handoff. Não duplicar F10 no context pack.
5. Corrigir os registros de Reyes e a cronologia: `pulso_do_mundo/pack_badlands/reyes.md`, `fichas/npc/reyes.md` e `campanha/cronologia_campanha.md`, removendo a antiga atribuição da apresentação das casas a Valk/Tio/alunos como se fosse outra apresentação e mantendo apenas o grupo canônico exato da seção 11.2.
6. Atualizar `faccoes/faccoes_geral.md` para Raffen -50 e acrescentar o resumo histórico de Cutter, sem duplicar o dossiê `raffen_shiv.md`.
7. Atualizar `sistema/registro_arquivos.md` e `plans/README.md` por último, depois de confirmar os destinos e nomes finais. Fazer a limpeza de `plans/` somente após validação manual de cada item.

**Nota posterior.** A ordem 1 a 7 é o plano de 31/12/2026. O registro de execução está na seção 13. A limpeza de `plans/` continua à espera de autorização explícita. Esta nota não encerra a seção 12.4.

### 12.4 Critérios de encerramento

A integração só deve ser considerada concluída quando o usuário tiver: (a) aplicado manualmente cada alteração no destino correto; (b) conferido que nenhum conteúdo histórico válido foi perdido; (c) verificado F10 e as fronteiras de conhecimento; (d) validado que os estados de Cutter, Node, casas e produção não foram exagerados; (e) atualizado o inventário e o registro de arquivos; e (f) confirmado o resultado. Até lá, o status correto é **guia consolidado; integração técnica pendente**.

Quem só tem este arquivo e o GitHub lê a seção 13.0 antes do resto. Ela separa a linha estável do commit da branch `auditoria/narracao`. O usuário ainda não confirmou o resultado. `plans/` não foi limpo. A seção 12.4 continua aberta.

**Nota posterior.** As propostas pontuais desta cópia de trabalho estão na seção 13.13. Não aplicam os oficiais. Não encerram esta seção. O critério (f) continua à espera do usuário.

---

## 13. Controle da cópia local — 31 de Dezembro de 2026

### 13.0 Como ler esta seção

Esta seção não é o guia de integração. As seções 11 e 12 dizem o que fazer. Esta seção registra o que a cópia de trabalho fez, o que não fez e o que ninguém confirmou.

- A edição das seções 11 e 12 foi publicada em `auditoria/narracao` e entrou na linha estável pelo PR #38, merge `24d938c`, pais `6a47317` e `e99195e`, em 1 de Janeiro de 2027. Não foi squash. A branch não foi apagada. O inventário do passo 7 entra no commit seguinte dessa branch, cujo pai é `e99195e`, e no merge desse commit na linha estável, também sem squash e sem apagar a branch.
- Quem abrir `feature/linha-estavel` em `24d938c` vê as seções 13.4 a 13.8 e a redação anterior de 13.0 e 13.1. A redação nova, a seção 13.9 e a tabela dos 38 nomes em `plans/README.md` estão no commit cujo pai é `e99195e`.

**Nota posterior.** A tabela de 38 nomes citada acima é a daquele commit. A contagem incluía `adds_lena_.md`, que está no `.gitignore` e fora do Git. A contagem atual válida é de 37 nomes. Para inventário e referências, prevalecem as seções 13.10 e 13.11.
- O registro descreve o diff contra `71d3083`, mais as quatro correções de `e99195e`. Não é releitura integral de cada arquivo.
- Onde esta seção divergir das seções 1 a 10, vencem as seções 11 e 12 no conteúdo, e esta seção no que diz respeito ao que o commit da auditoria contém.

Nada aqui está **confirmado**. Confirmação é aceitação do usuário, por escrito, depois de ver o resultado.

### 13.1 Versões

| Papel | Onde | Commit |
|---|---|---|
| Estado A, antes do PR #38 | `feature/linha-estavel` até o PR #37 | `6a47317` |
| Base da primeira publicação na auditoria | pai de `7ea14d6` | `71d3083` |
| Pin com que as seções 11 e 12 foram escritas | pai do merge `6a47317` | `436fee9` |
| Quatro ressalvas do auditor | `auditoria/narracao` | `e99195e` |
| Linha estável no PR #38 | `feature/linha-estavel` | `24d938c` |
| Inventário do passo 7 | `auditoria/narracao`, pai `e99195e` | este commit |

Os arquivos oficiais coincidiam entre `6a47317` e `71d3083`. O estado narrativo integrado está em `24d938c`. O inventário do passo 7 está neste commit e no merge seguinte da linha estável. Isso não é confirmação do usuário.

**Nota posterior.** “Este commit”, nesta subseção, é o inventário cujo pai é `e99195e`. A contagem corrigida para 37 nomes está nas seções 13.10 e 13.11.

### 13.2 Três marcas

- **Aplicado:** a alteração está no diff deste commit contra `71d3083`, na branch `auditoria/narracao`.
- **Verificado:** o diff dessa alteração foi lido e a frase resultante foi procurada no arquivo, em 31/12/2026. Não é releitura integral do arquivo. Não é aceitação.
- **Confirmado:** o usuário aceitou. Nenhum item desta passagem está confirmado.

Uma marca não promove a seguinte. Aplicado não é verificado. Verificado não é confirmado.

### 13.3 Frases de chegada

Usar estas formulações. Não acrescentar quantidade, lote, data de produção, sobrevivente ou paradeiro.

- **Cutter:** Recon 04/08 e debrief feitos, sem raid. Destino de Cutter e estado atual da célula desconhecidos. Sem vigilância contínua confirmada.
- **Casas:** Conhecem o projeto: Ryan, Reyes, Valkirya, Tio Gringo, Sasha, Lira e os alunos presentes. O restante do Pack não foi informado. Sem aprovação de produção em escala, sem equipe de produção ativa e sem casas entregues ao coletivo.
- **Destilaria:** pequena produção experimental inicial de bebida destilada, sob Elias; sem volume nem rendimento; não depende de Ryan.
- **Node:** aprovado por Reyes em 03/07, escopo água + biodigestor, papéis delegados. Aprovação não é componente instalado, testado ou em operação. A produção de Elias e de Mara não prova o Node.
- **Partida:** Ryan decidiu ficar mais uma semana. Sair ao fim dela é decisão dele, sem cobrança.
- **F10 da porta:** a conversa da porta de Night City ficou entre Ryan e Valkirya. Sasha e Lira não a ouviram.

### 13.4 Registo por destino

O estado esperado é a frase correspondente da seção 13.3. A coluna “Alteração” diz o que o diff contra `71d3083` mudou. A marca “Verificado” desta tabela é a leitura desse diff mais a busca da frase no arquivo, em 31/12/2026. Confirmado: não, em todas as linhas.

Nenhum arquivo de `plans/` foi copiado por cima do destino. Os preparados continuam com as frases antigas. Não são o estado B.

| Destino | A em `71d3083` | Alteração na cópia | Não alterado | Marca |
|---|---|---|---|---|
| `sistema/fatos_duros.md` | F11 e L03: time de produção sabe; E014 com produção aprovada. L02: Node em progresso. | F11/L03 na frase das casas. L02: Node aprovado, filtragem e biodigestor não confirmados. | O resto dos fatos. | Aplicado. Verificado. |
| `logs/context_pack_atual.md` | Nove linhas. Destilaria “primeiro ciclo”. F11 sem o grupo. Debrief “vigilância se precisar”. Porta NC sem dizer quem ouviu. | Essas linhas nas frases B. Item 9 aponta a ordem do handoff e mantém este pack como NOW. | MOTOR e Boca. | Aplicado. Verificado. |
| `logs/handoff_atual.md` | Cutter “vigilância se precisar”. Destilaria “primeiro ciclo”, também na linha de estado do prompt. | Snapshot de Cutter e destilaria, e a mesma frase de destilaria dentro do prompt. | A cerca da Boca e o resto do prompt. P008 não entrou. A linha de estado do prompt ainda diz “porta NC esclarecida”, sem repetir quem ouviu. O limite está no pack. | Aplicado. Verificado. |
| `event_queue.md` | E007 em progresso técnico. E008 “a célula continua onde a recon deixou”. E012 revelação parcial. E014 implícito. E019 ainda plano, na tabela ativa. | E007/E008/E012/E014 nas frases B. E019 passou para resolvidos: cinco câmaras, sessão 034. Cabeçalho pós-036, com o plano diretor marcado como não-NOW. | E001, E004–E006, E011, E015–E018, E020. | Aplicado. Verificado. |
| `logs/projetos_ryan.md` | Relógio 06/08. E019 “construção não começou”. E007 sem limite técnico. E012 “revelação geral ainda parcial”. | Relógio 11/08. E019 concluído na 034, com parágrafo de estado por cima da spec. E007 e E012 nas frases B. | A spec de três câmaras. E020. Torre HMG. | Aplicado. Verificado. |
| `pulso_do_mundo/pack_badlands/badlands_node.md` | O arquivo não existia. | Arquivo novo. Aprovação e delegação são fatos. A §3 não trata filtragem como progresso confirmado. | A cópia em `plans/badlands_node.md`, que ainda cita a fila antiga. | Aplicado. Verificado. Entrou no Git em `7ea14d6` e está em `24d938c`. |
| `sistema/set_lugares.md` | Olaria “não está montada”. Sem linhas de Mara, Elias e Tomas. Sem cartões de estufa, refinaria e destilaria. | Três linhas em Onde achar. Três cartões na frase de produção. Olaria de cinco câmaras desde a 034. | A tabela antiga, até Kaz. Os outros cartões. | Aplicado. Verificado. |
| `pulso_do_mundo/pack_badlands/pulso_geral.md` | Catalisador de anúncio público. Supervisão de recrutas. Gancho “conversa sobre recrutas”. Cabeçalho 03/08. | Leitura de 11/08: não inventar ciclos 034–036. Catalisador sem rolagem de anúncio. Observação: membros estabelecidos. Gancho sem reabrir avaliação. | O cabeçalho de 03/08. A tabela de limiares. O calendário histórico. | Aplicado. Verificado. |
| `pulso_do_mundo/pack_badlands/recrutas.md` | Motivações de novatos sob monitoramento. Alunos chamados de time de produção. | Cabeçalho de 11/08 e motivações na frase de produção. O nome do arquivo ficou. | As perguntas de 15/07. | Aplicado. Verificado. |
| `facoes/pack_badlands.md` | 11/07 ao time de produção. 14/07 com resposta prometida. Cabeçalho até a 033. | Cabeçalho até a 036. Essas datas e a relação com Reyes na frase das casas. Mara, Elias e Tomas como estabelecidos nas notas de pendência. | Condor, Corujas, cerca, viagens e o resto do calendário. | Aplicado. Verificado. |
| `reputacao.md` | Números já +78 / -50 / -35. Notas com camp intacto, E014 intacto, e os três como recrutas. | Cabeçalho até a 036, sem delta em 034–036. Notas de Raffen, Reyes, Mara, Elias e Tomas. Números iguais. | As outras linhas numéricas. O preparado em `plans/reputacao.md`. | Aplicado. Verificado. |
| `heat.md` | Cabeçalho até a 033. Intercepto com “camp leste intacto”. | Cabeçalho até a 036. Heat Global continua Média. Sem delta em 034–036. A recon de 04/08 fica histórica. | O resto da escala de Heat. | Aplicado. Verificado. |
| `relacionamentos/faccao_relacionamentos.md` | Até a 033. Raffen em vigilância. | Até a 036. Pack +78. Partida é dele. Casas no grupo. Raffen latente, sem vigilância contínua. | O preparado em `plans/`. | Aplicado. Verificado. |
| `consequencias/consequencias_persistentes.md` | Até a 033. Impacto de E014 com produção aprovada. Segredo nomeava time de produção. | Acréscimo 034–036, com a porta privada e sem delta numérico. Impactos de casas e de E014 na frase B. | O miolo histórico das sessões. Resumos e chats não foram reescritos. | Aplicado. Verificado. |
| `board/board_campanha.md` | Noite de 10/08. Rumor “camp leste ainda lá”. Rodapé ainda na 033. | Tarde de 11/08. Frases de Cutter, partida, casas e Node. Rodapé na 036. O plano diretor fica marcado como não-NOW. | A lista de pistas. | Aplicado. Verificado. |
| `board/arco_ativo.md` | Vigente 034, próxima 035. “Camp leste ainda lá”. | Cabeçalho 036/037. Semana de despedida. Cutter e destilaria nas frases B. Partida sem cobrança. | Batidas e a regra de o pack vencer o arco. | Aplicado. Verificado. |
| `economia.md` | Sem P008. Casas com produção aprovada. Destilaria como excedente. Node: “Biodigestor + filtragem; recrutas com autonomia”. | P008 pela sessão 012, sem preço nem instalação. Casas e destilaria na frase B. A linha do Node foi corrigida na seção 13.7. | Estoque restante. O patch dizia sessão 011; não foi usado. | Aplicado. Verificado. |
| `facoes/faccoes_geral.md` | Raffen -45 e “vigilância E008”. | -50, com a frase de Cutter e o link para o dossiê. O dossiê não substitui a ficha. | O resto das facções. | Aplicado. Verificado. |
| `fichas/npc/reyes.md` | Apresentação e E014 ainda como produção ou lista incompleta. | 14/07 e a linha seguinte no grupo da frase das casas, sem escala. | A linha de 01–02/07 sobre receber Mara, Elias e Tomas. | Aplicado. Verificado. |
| `pulso_do_mundo/pack_badlands/reyes.md` | Motivação de avaliar recrutas. E014 pendente. | Motivação de autonomia. E014 resolvido no grupo, sem escala. | O snapshot datado de 14/07 de manhã. | Aplicado. Verificado. |
| `campanha/cronologia_campanha.md` | 11/07 e 14/07 como time de produção. Destilaria como primeiro ciclo. | Essas passagens e o bloco de 06–10/08 nas frases B. | Condor, Corujas e o resto da cronologia. | Aplicado. Verificado. |
| `campanha/plano_diretor.md` | Relógio e o arco A4 ainda em revelação parcial e primeiro ciclo. Raffen “célula observada, não eliminada”. | Relógio, A4 e a linha de fatos de infraestrutura nas frases B. | O resto do plano. Não determina fala nem decisão do Ryan. | Aplicado. Verificado. |
| `campanha/arcos/arcos_secundarios.md` | Corpo de S02 com produção aprovada e time de produção. S01/S03 em primeiro ciclo. | Índice S02–S04 e esses corpos nas frases B. | Os outros arcos. | Aplicado. Verificado. |
| `fichas/npc/tio_gringo.md` | 11/07 “time de produção”. Relação com orgulho desse time. | As duas linhas: trabalho de oficina, resto do Pack não informado. | O resto da ficha. | Aplicado. Verificado. |
| `sistema/roteiro_pendencias.md` | E008 ainda pedia o debrief e mantinha o acampamento como em 04/08. | O cartão E008 fechado: recon e debrief feitos, paradeiro desconhecido. | Os outros cartões. | Aplicado. Verificado. |
| `campanha/faccoes/raffen_shiv.md` | Bloco temporário pedia alterar -45 para -50 e outros destinos. | O bloco foi retirado. Ficou uma linha: -50 já está na ficha, paradeiro desconhecido, morte não registrada. | O corpo do dossiê. | Aplicado. Verificado. |
| `sistema/registro_arquivos.md` | Árvore sem `campanha/` e sem `badlands_node.md`. | Esses dois caminhos, marcados como não-boot. O dossiê não substitui `facoes/`. | O patch `registro_arquivos_patch.md` não foi aplicado. | Aplicado. Verificado. |
| `fichas/notas_narrador/ryan_valor_pack.md` | “Reyes aprova por dentro e segura o farol (F11)”. | Reyes conhece as casas e não anuncia. | O resto da nota de valor. | Aplicado. Verificado. |
| `plans/relatorio_auditoria_cyberpunk_red_linha_estavel.md` | Relatório de regras e de narração. | Nenhuma nesta passagem. O P0 mecânico já está na linha desde o PR #35. | O arquivo inteiro. | Não aplicado. |
| `plans/guia_integracao_atualizado.md` | Conta 45 e ainda fala em primeiro ciclo. | Nenhuma. Este guia substitui aquele como instrução. | O arquivo. | Não aplicado. Não usar. |

### 13.5 Inventário de `plans/` em 31/12/2026

A pasta tem 38 nomes, contando `README.md`. A conta antiga de 37 não inclui este guia. `set_lugares_patch.md` sem sufixo não está no disco. Nada foi apagado.

**Nota posterior.** Os 38 nomes e a lista abaixo são o registro de 31/12/2026. Essa contagem incluía `adds_lena_.md`. Esse arquivo está no `.gitignore` e fora do Git. A lista não o cria. A contagem atual válida é de 37 nomes no commit. A conferência está na seção 13.11.

**Desta auditoria, não copiar cru:** `arco_ativo_patch.md`, `badlands_node.md`, `board_campanha_patch.md`, `consequencias_persistentes_patch.md`, `context_pack_atual_patch.md`, `economia_braco_reaper_patch.md`, `event_queue.md`, `faccao_relacionamentos.md`, `guia_integracao_atualizado.md`, `guia_integracao_cyberpunk_atualizado.md`, `handoff_atual_patch.md`, `heat.md`, `pack_badlands_faccao.md`, `projetos_ryan.md`, `pulso_geral_pack_badlands.md`, `recrutas_pack_badlands.md`, `registro_arquivos_patch.md`, `relatorio_auditoria_cyberpunk_red_linha_estavel.md`, `reputacao.md`, `set_lugares_patch_v2.md`.

**Não integrar de novo:** `add-cyberpunk-red-mechanics.md` (done; o ruleset vivo é 1.4.0), `add_cyberpunk_mecanichs.md` (cancelled), `add_reina_armor_energy_shield.md`, `adds_lena_.md`, `adds_reina.md`, `alex_specter_kane_vida_pessoal.md`, `auditoria_combates_canonicos.md`, `echo_vida_pessoal_relacoes.md`, `Leopold_Habsbruck_consolidado.md`, `nia_brooks.md`, `Notas_extras_safehouse_e_dinamicas.md`, `olaria_integrada_pack.md`, `ryan_relacoes_veiculos_patrimonio.md`, `stitch_vida_pessoal_dinamica_crew.md`. O SoT desses já está na ficha, na nota ou no projeto indicado pelo `plans/README.md`.

**Fora desta passagem:** `agent_security.md` continua a fonte de F19. `phase_2.md` é plano histórico e ainda cita ruleset 1.1.0; não foi editado. `CONTEXTO E DIRETRIZES — CONTINUID.md` não entra na matriz 12.2 e não foi aplicado. `README.md` ganhou uma linha para este guia, com status `in_progress`.

### 13.6 O que ficou de propósito

- Resumos e chats fechados, incluindo a palavra antiga nos resumos 011, 016, 034 e 035.
- `logs/context_pack_pack.md` é o congelamento de 05/08, não o NOW.
- Logs de pulso já escritos, como `logs/pulso_20260703.md` e `logs/pulso_20260802.md`.
- “Primeiro ciclo” em `pulso_do_mundo/crew/jax.md` e `stephania_stitch.md` é o primeiro pulso em Night City, não a destilaria.
- A spec antiga de três câmaras em `logs/projetos_ryan.md`.
- As perguntas do pulso de 15/07 em `recrutas.md`, debaixo do estado de 11/08.
- Os arquivos de `plans/` citados acima, ainda com as frases que a seção 11 manda corrigir antes de qualquer cópia.

### 13.7 Continuação

O controle acima descreve o diff anterior a esta continuação. O que for integrado depois entra aqui, com as mesmas três marcas. Nada disto promove um item a confirmado.

**Lacuna que a seção 13.4 tinha deixado em A, corrigida nesta continuação:**

- `economia.md`, linha do Badlands Node. A era “Protótipo em progresso / Biodigestor + filtragem; recrutas com autonomia”. Passou a “Aprovado; estágio técnico não confirmado / Sem filtragem nem biodigestor instalados. Mara, Elias e Tomas são membros estabelecidos”. Estoque restante não foi mexido. Aplicado. Verificado na frase. Confirmado: não.
- `pulso_do_mundo/pack_badlands/reyes.md`, dois ganchos vivos que ainda tratavam Mara, Elias e Tomas como recrutas em avaliação. Passaram a recon de rotina e a conversa de expansão, defesa, água ou oficina, sem reabrir avaliação. O snapshot de 03/07 e o de 14/07 de manhã ficaram. Aplicado. Verificado na frase. Confirmado: não.
- `plans/README.md` ganhou a lista de staging da auditoria e aponta para esta seção. Não reclassifica os 38 nomes como planos `done`. Aplicado. Confirmado: não.

**Nota posterior.** A frase dos 38 nomes descreve esta continuação, não a tabela das seções 13.10 e 13.11.

A integração desta continuação entrou no commit de `auditoria/narracao` cujo pai é `71d3083`, publicado em 1 de Janeiro de 2027. Nenhum preparado de `plans/` foi copiado. Nessa altura a linha estável ainda estava em `6a47317`. O PR #38 passou a incluí-la em `24d938c`. A seção 12.4 continua aberta. Nada foi confirmado pelo usuário.

### 13.8 Leitura do auditor sobre `7ea14d6`

A leitura externa de `7ea14d6` não pediu outra integração. Pediu quatro correções antes de qualquer confirmação. Elas entram no commit de `auditoria/narracao` cujo pai é `7ea14d6`. Confirmado: não. A seção 12.4 continua aberta. O PR #38 fez esse merge em `24d938c`, sem squash e sem apagar a branch.

| Destino | O que `7ea14d6` ainda dizia | Alteração nesta cópia | Não alterado | Marca |
|---|---|---|---|---|
| `campanha/faccoes/raffen_shiv.md` | O corpo mandava manter vigilância, postura de vigilância após 04/08, e E008 como vigilância residual a verificar. A seção 13.4 tinha preservado esse corpo. | A recomendação de 04/07 fica datada. O debrief não autoriza vigilância contínua. E008 fica residual, sem ação e sem paradeiro. | O relato da torre, da patrulha e da recon. A morte de Cutter continua fora. | Aplicado. Verificado na frase. |
| `logs/context_pack_atual.md` | Pendência Cutter: “Célula onde deixou.” E012: “Casas interno / revelação pack”. | Cutter na frase de paradeiro desconhecido. E012 no grupo que já viu as casas, sem escala. | MOTOR e Boca. | Aplicado. Verificado na frase. |
| `economia.md` | Tabela Atores: Elias “autonomia Node”; Mara “Node”; Tomas “sob monitoramento”; oficina com “linha casas”; Node com output de água e biodigestão. A linha principal do Node já estava corrigida. | Notas dos três sem implementação confirmada e sem monitoramento. Oficina sem linha de casas. Node sem output confirmado. | P008, estoque e as outras linhas de atores. | Aplicado. Verificado na frase. |
| `pulso_do_mundo/pack_badlands/reyes.md` | Seção “Visão sobre os Novos Recrutas” ainda perguntava integração e reservas. 14/07 listava só Valk, Tio e alunos. | As perguntas de avaliação saíram. 03/07 fica como registo desse dia, não como supervisão atual. 14/07 nomeia o grupo canônico e continua a ser o instantâneo da manhã de 15/07. | Os dois ganchos já corrigidos em 13.7. O cabeçalho de motivações. | Aplicado. Verificado na frase. |

### 13.9 Inventário do passo 7

O passo 7 da seção 12.3 pedia classificar cada nome de `plans/` e atualizar o README, sem apagar. `sistema/registro_arquivos.md` já tinha `campanha/` e `badlands_node.md` no merge `24d938c`. `plans/README.md` tem a tabela dos 38 nomes. A contagem foi conferida com a pasta: 38 linhas e 38 arquivos. `set_lugares_patch.md` sem sufixo continua ausente.

Marca: aplicado neste commit. Verificado na contagem. Confirmado: não.

Esta edição entra no commit de `auditoria/narracao` cujo pai é `e99195e`. O merge desse commit na `feature/linha-estavel` não é squash e não apaga a branch.

Nada foi apagado. A limpeza de `plans/` continua à espera de validação manual de cada item. A seção 12.4 continua aberta. O critério (f) não está cumprido. Esta passagem não é confirmação do usuário.

A contagem de 38 incluía `adds_lena_.md`, que está no `.gitignore` e fora do commit. A correção está na seção 13.10.

**Nota posterior.** As frases de 38 nomes nesta seção 13.9 são o registro daquele momento. A contagem atual válida é a das seções 13.10 e 13.11: 37 nomes no commit.

### 13.10 Três correções em `d706262`

A leitura de `d706262` pediu três correções nos oficiais e a contagem certa. Confirmado: não. Nada em `plans/` foi apagado. A seção 12.4 continua aberta.

| Destino | O que `d706262` ainda dizia | Alteração nesta cópia | Não alterado | Marca |
|---|---|---|---|---|
| `sistema/roteiro_pendencias.md` | A seção Reyes ainda marcava o debrief como futuro. A nota seguinte mandava fazê-lo na chegada. | A seção fica histórica: fechado na 033, no pátio, em 06/08. Sem raid, sem base, sem vigilância contínua. A nota seguinte não reabre o debrief. | O cartão E008. O relato jogado no resumo 033. | Aplicado na cópia. Verificado na frase. |
| `pulso_do_mundo/pack_badlands/recrutas.md` | A relação com Ryan validava o Node. Os ganchos vivos tratavam os três como novatos. | Autonomia em 11/08. Node sem componente confirmado. Protótipo sem linha. Ganchos sem recruta, relatório formal nem “novato mecânico”. | O cabeçalho de 11/08. As perguntas de 15/07. Os eventos datados de julho. | Aplicado na cópia. Verificado na frase. |
| `facoes/pack_badlands.md` | A oficina tinha capacidade `casas`. | Capacidade: metalurgia, peças e protótipo de casas, pontual, sem linha. | O grupo que já viu o protótipo. O evento datado de 02/07. | Aplicado na cópia. Verificado na frase. |
| `plans/README.md` | A tabela contava 38 e ligava `adds_lena_.md`. | 37 nomes no commit. `adds_lena_.md` marcado ausente. | Os arquivos de `plans/`. Nenhum foi apagado. | Aplicado na cópia. Verificado na contagem. |

Esta correção entra no commit de `auditoria/narracao` cujo pai é `8ed40c7`. Confirmado: não. Não houve merge na linha estável.

### 13.11 Conferência do passo 7

As três correções e o inventário já estavam na cópia. Esta passagem confere o registro, os 37 nomes e as referências dos arquivos alterados. Confirmado: não. Nada em `plans/` foi apagado. Entra no mesmo commit, pai `8ed40c7`.

| Conferência | Resultado | Marca |
|---|---|---|
| `sistema/registro_arquivos.md` | A árvore foi confrontada com a pasta. `campanha/`, `badlands_node.md`, `recrutas.md`, `facoes/pack_badlands.md` e `roteiro_pendencias.md` já estão no mapa. Os caminhos concretos do mapa existem, de `sessao_resumo_001.md` a `sessao_resumo_036.md`. Sem divergência de destino. O arquivo não foi editado. | Aplicado: a conferência. Verificado nos caminhos. Confirmado: não. |
| `plans/README.md` e a seção 13.10 | O commit tem 37 nomes. A tabela lista esses 37 e marca `adds_lena_.md` como ausente, no `.gitignore` e fora do commit. O nome com travessão longo coincide com o arquivo. | Aplicado na cópia da seção 13.10. Verificado nesta passagem, nome a nome. Confirmado: não. |
| Referências | Os links dos arquivos alterados, do README e deste guia resolvem. O pack deixa de apontar § rotina, que não existe, e passa a apontar § Nota seguinte. As seções do arquivo são E015, Canal reserva, Reyes fechado na 033, E008 e Nota seguinte. | Aplicado neste commit. Verificado no título. Confirmado: não. |
| Consistência dos três oficiais | Debrief fechado no pack, no handoff, na fila, no board e no cartão. `economia.md` mantém a oficina sem linha de casas. `facoes/pack_badlands.md` deixa o protótipo pontual. Os ganchos vivos de `recrutas.md` não tratam os três como novatos. As perguntas de 15/07 continuam no arquivo. | Verificado na frase destes arquivos. Não é releitura integral. Confirmado: não. |

A seção 12.4 continua aberta. O critério (f) não está cumprido. A limpeza de `plans/` continua à espera de autorização explícita.

### 13.12 Precedência das contagens

As notas “Nota posterior” nas seções 11.9, 11.11, 12, 12.2, 12.3, 13.0, 13.1, 13.5, 13.7 e 13.9 entram neste commit de `auditoria/narracao`, cujo pai é `50deeb8`. O texto anterior de cada seção permanece. Confirmado: não. A seção 12.4 continua aberta. Nenhum arquivo oficial foi alterado. Nada em `plans/` foi apagado.

### 13.13 Propostas pontuais após a auditoria de `c64c9c0`

Esta passagem não aplica correção em arquivo oficial. Os oficiais citados continuam como estavam em `c64c9c0`. As propostas estão em [propostas_correcao_pontual_auditoria.md](propostas_correcao_pontual_auditoria.md). Existir esse arquivo não é integração. Não copiar o arquivo por cima de nenhum destino. Aplicar só o bloco que o usuário aceitar, no destino indicado, sem levar o restante.

A seção 12.4 continua aberta. O critério (f) não está cumprido. Nada em `plans/` foi apagado. A limpeza não começou. Confirmado: não.

A contagem válida no commit `c64c9c0` continua a ser 37 nomes. O arquivo de propostas entra na cópia de trabalho e só passa a contar depois de um commit. Este texto não altera as seções 13.10 e 13.11.

| Inconsistência | Proposta | Evidência | Marca |
|---|---|---|---|
| A4 diz que o Node avançou | Trocar só esse ponto de partida | A tabela E007 do mesmo arquivo já limita filtragem e biodigestor | Não aplicado |
| `arcos_encerrados.md` trata E008 como vigilância, o Node como implementação e as casas como revelação pendente, e mistura a conversa privada | Trocar a conclusão L e três linhas da tabela | O resumo 036 separa a manhã da tenda. A fila já tem E008, E007 e E012 | Não aplicado |
| A nota de Sasha diz que a despedida não fechou | Nota da 036, com +20 igual. Lira ganha a conversa, com +28 igual | Resumo 036: conversas feitas, sem delta de reputação | Não aplicado |
| O pulso do Tio está em 03/08 e fala em time de produção | Não re-rolar. Qualificar o evento de 11–14/07 e o gancho no presente | A ficha já descreve oficina, não equipe. Os resumos 029, 033 e 034 não são pulso | Não aplicado |
| Julho afirma avanço de biodigestor e filtragem | Manter o período e marcar a fonte como sessão 010 | O resumo 010 diz que tomavam forma. Os resumos 012, 013 e 015 não confirmam instalação | Não aplicado |

Ficam com o usuário: aplicar algum bloco; copiar “Semana combinada” para fora do resumo 036; re-rolar o pulso do Tio até 11/08. Nenhuma das três foi feita. Não houve commit nem push.

**Nota posterior.** A tabela acima é a primeira redação desta cópia de trabalho, antes da revisão integral. Não foi aplicada. A segunda versão consolidada do mesmo arquivo de propostas é a que vale para uma aplicação futura. A tabela acima não se aplica por cima dela. As seções 13.10, 13.11 e 13.12 não foram reescritas. A seção 12.4 continua aberta. O critério (f) não está cumprido. Confirmado: não.

| Inconsistência | Segunda versão | Evidência | Marca |
|---|---|---|---|
| A4 diz que o Node avançou | Bloco 1, como na primeira redação | A tabela E007 do mesmo arquivo já limita filtragem e biodigestor | Não aplicado |
| Três linhas de `arcos_encerrados.md` | Bloco 2.2, como na primeira redação: E008 residual, E007 sem instalação, E012 no grupo que já viu | A fila já tem E008, E007 e E012 | Não aplicado |
| A conclusão L mistura a conversa da tenda | Bloco 2.1 ajustado: manhã e tenda separadas; a conduta de Sasha não é frase ouvida; “como amigos” fica; “Semana combinada” não sai do resumo 036; “sem cobrança” cita o board; a fonte do resumo continua textual | Resumo 036; board | Não aplicado |
| A nota de Sasha | Bloco 3 ajustado: “despedida calorosa” de 019 permanece; a conversa da 036 entra; sem delta; +20 igual; a nota não declara fim da cautela. Lira, aprovada, +28 igual | Resumos 019 e 036 | Não aplicado |
| O pulso do Tio | Não re-rolar. Presença documentada: forja 05/08, forja 06/08, início da olaria na manhã de 07/08. O rótulo “Time de produção” fica, com ressalva. “Pedido de recruta” fica, como linguagem de 03/08 | Resumos 029, 033 e 034; ficha do Tio | Não aplicado |
| Sessão 010 na cronologia e nas consequências | Blocos 5.1 e 5.3, como na primeira redação: manter a frase e marcar o limite | Resumo 010 | Não aplicado |
| Cronologia de 16–21/07 | Bloco 5.2 ajustado: a entrada não é relatório de instalação. A fórmula de biodigestor e filtragem a tomar forma é só a sessão 010. Os resumos 012, 013 e 015 não confirmam componente instalado | Resumos 010, 012, 013 e 015 | Não aplicado |

A segunda versão traz, no fim, “Pendências relacionadas — fora desta aplicação”: fichas de Sasha e Lira paradas em 019; “linha de produção” no resumo 010; a ficha do Tio sem Sasha e Lira na lista de 14/07; a formulação da porta no handoff, como conhecimento do narrador. Esses quatro itens não são correção aprovada e não se aplicam por esta nota. Aplicar um bloco continua à espera do usuário. Não houve commit nem push.

**Nota posterior.** O fecho do parágrafo anterior, a frase “Não houve commit nem push.” e a coluna “Não aplicado” da tabela da segunda versão registam a cópia anterior ao commit `586ec6a4dd8643b9b354a4fe7f4b61e529a6f2d7`. A primeira tabela continua sem aplicação. A redação dela não entrou nos oficiais. A nota que deixava a segunda versão para uma aplicação futura descreve essa mesma cópia anterior.

Os oito blocos da segunda versão foram aplicados nesse commit, na branch `auditoria/narracao`, com a mensagem `docs(campaign): apply approved narrative corrections`. O diff altera seis oficiais e mais nenhum: `campanha/plano_diretor.md`, `campanha/arcos/arcos_encerrados.md`, `reputacao.md`, `pulso_do_mundo/pack_badlands/tio_gringo.md`, `campanha/cronologia_campanha.md` e `consequencias/consequencias_persistentes.md`. São 22 inserções e 10 remoções. A validação desse diff e desses seis arquivos foi confirmada pelo usuário. O commit está publicado em `origin/auditoria/narracao`.

“Semana combinada” não saiu do resumo 036. O pulso do Tio não foi re-rolado para 11/08. As quatro pendências do parágrafo anterior não entraram nesse commit. Esta nota também não as aplica. Nada em `plans/` foi apagado. As seções 13.10, 13.11 e 13.12 não foram reescritas. A conta continua a ser 37 nomes. A proposta e o roteiro permanecem fora dessa conta.

A seção 12.4 continua aberta. O critério (f) não está cumprido para a integração inteira. A confirmação do usuário cobre a aplicação destes oito blocos. `feature/linha-estavel` permanece em `d706262c885433648c38487478cb5c2d1495176f`. Não houve merge, cherry-pick nem alteração nessa branch.
