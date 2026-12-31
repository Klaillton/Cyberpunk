# Relatório de auditoria --- Cyberpunk RED RPG

**Branch analisado:** `feature/linha-estavel`\
**Repositório:** `Klaillton/Cyberpunk`\
**Data da análise:** 29/12/2026\
**Escopo:** regras mecânicas, hierarquia normativa, versionamento, motor
narrativo e autonomia de NPCs.\
**Natureza:** auditoria documental. Nenhum arquivo do repositório foi
alterado.

------------------------------------------------------------------------

## 1. Resumo executivo

A estrutura geral do projeto é aproveitável, mas foram identificadas
inconsistências que podem levar a interpretações diferentes das regras
conforme o documento consultado.

Os problemas mais relevantes são:

1.  Hierarquia contraditória entre RAW, house rules, fichas e fatos
    canônicos.
2.  Cutoff mecânico desatualizado nas house rules.
3.  Identificação incorreta do ruleset em instruções de combate.
4.  Metadados e versões de módulos não sincronizados.
5.  Critérios divergentes de avanço e estagnação no motor narrativo.
6.  Duplicação de regras em documentos que deveriam ter fontes canônicas
    únicas.
7.  Instruções de autonomia de NPCs que, apesar de corretas em intenção,
    não estão suficientemente operacionalizadas.

**Conclusão:** recomenda-se uma revisão documental P0/P1 antes de
acrescentar novas regras ou conteúdo narrativo. A revisão deve preservar
fichas, backgrounds, fatos canônicos e decisões já estabelecidas na
campanha.

------------------------------------------------------------------------

## 2. Critérios e limites da análise

A análise priorizou os documentos de integridade das regras, instruções
do narrador, motor de cena, agência dos NPCs, módulos de regras RED,
house rules, versionamento, cartão de vozes e pulso da Valk.

As classificações utilizadas são:

-   **Certeza:** divergência textual ou documental diretamente
    identificável.
-   **Provável:** interpretação consistente com os documentos, mas que
    depende de confirmar a intenção de design.
-   **A verificar:** possível divergência mecânica que exige confronto
    com o livro oficial ou com a decisão efetivamente adotada na mesa.

Esta auditoria é documental. Não equivale a uma validação integral de
todas as regras do livro Cyberpunk RED nem de todos os arquivos do
repositório.

------------------------------------------------------------------------

# PARTE I --- INTEGRIDADE DAS REGRAS

## 3. Hierarquia normativa contraditória

**Prioridade:** P0\
**Classificação:** Certeza

Foram encontradas hierarquias diferentes entre os documentos centrais.

O documento `sistema/regras_red/00_integridade_regras.md` apresenta uma
ordem em que RAW aparece acima das house rules.

Já `sistema/instrucoes_projeto.md` e `sistema/versionamento_regras.md`
dão precedência a fatos canônicos específicos, fichas e house rules
sobre o livro.

Isso cria uma contradição: uma house rule pode prevalecer em uma
instrução geral e perder para o RAW quando a narradora consulta o
documento de integridade.

### Risco

A mesma situação de jogo pode receber resoluções mecânicas diferentes,
dependendo do documento consultado.

### Recomendação

Definir uma única hierarquia normativa e replicá-la, sem variações, nos
documentos que precisam conhecê-la:

1.  **Fatos canônicos e decisões específicas da campanha** ---
    determinam o estado estabelecido do mundo, personagens, equipamentos
    e resultados já registrados.
2.  **House rules aprovadas** --- prevalecem sobre o RAW nos pontos em
    que a campanha decidiu modificá-lo.
3.  **RAW do Cyberpunk RED e DLCs adotados** --- regra oficial nos
    pontos não modificados pela campanha.
4.  **Decisões provisórias de mesa** --- aplicáveis somente quando
    identificadas como provisórias e registradas para posterior
    confirmação.
5.  **Memória ou inferência da IA** --- nunca constitui autoridade
    normativa.

É importante distinguir autoridade factual de autoridade mecânica: uma
ficha pode ser a fonte de verdade para os atributos de um personagem,
enquanto a resolução de uma ação continua subordinada às regras
mecânicas e house rules.

### Arquivos envolvidos

-   `sistema/regras_red/00_integridade_regras.md`
-   `sistema/instrucoes_projeto.md`
-   `sistema/versionamento_regras.md`

------------------------------------------------------------------------

## 4. Cutoff mecânico desatualizado nas house rules

**Prioridade:** P0\
**Classificação:** Certeza

Há divergência entre o cutoff registrado em
`sistema/house_rules/regras_campanha.md` e a tabela de versionamento.

  -----------------------------------------------------------------------
  Documento                           Regra registrada
  ----------------------------------- -----------------------------------
  `versionamento_regras.md`           Sessões 017--028: ruleset 1.3.0;
                                      sessão 029 em diante: 1.4.0

  `00_integridade_regras.md`          Sessões 017--028: 1.3.0; atual:
                                      1.4.0

  `diretrizes_narrador.md`            Sessões 017--028: 1.3.0; atual:
                                      1.4.0

  `house_rules/regras_campanha.md`    Sessões a partir da 017: 1.2.0
  -----------------------------------------------------------------------

### Risco

A narradora pode aplicar a versão 1.2.0 a sessões que deveriam utilizar
1.3.0 ou 1.4.0.

### Recomendação

Atualizar o cutoff das house rules para refletir a tabela oficial de
versionamento. Preservar explicitamente o tratamento histórico das
sessões anteriores ao cutoff, sem retcon mecânico.

### Arquivos envolvidos

-   `sistema/house_rules/regras_campanha.md`
-   `sistema/versionamento_regras.md`
-   `sistema/regras_red/00_integridade_regras.md`
-   `sistema/diretrizes_narrador.md`

------------------------------------------------------------------------

## 5. Identificação incorreta do ruleset no módulo de combate

**Prioridade:** P0\
**Classificação:** Certeza

Em `sistema/regras_red/02_combate.md`, a seção de registro orienta que o
resumo de combate receba:

`Ruleset: 1.1.0`

Entretanto, a versão mecânica atual indicada nos documentos centrais é
1.4.0.

Também é necessário distinguir a versão individual do módulo da versão
global do ruleset. Um módulo pode estar na versão documental 1.2.0 sem
que isso signifique que a campanha utiliza o ruleset global 1.2.0.

### Risco

Resumos de sessão podem registrar uma versão incorreta e dificultar a
reconstrução das regras utilizadas em cada encontro.

### Recomendação

Substituir a referência antiga pela versão global aplicável e padronizar
a nomenclatura:

-   `Module version`: versão documental daquele módulo.
-   `Ruleset`: versão global das regras da campanha aplicada à sessão.

### Arquivo envolvido

-   `sistema/regras_red/02_combate.md`

------------------------------------------------------------------------

## 6. Versionamento e metadados não sincronizados

**Prioridade:** P1\
**Classificação:** Certeza

Foram identificadas divergências entre versões individuais e o registro
central.

Exemplo identificado:

  Arquivo              Versão declarada   Versão registrada no controle central
  ------------------ ------------------ ---------------------------------------
  `09_veiculos.md`                1.1.1                                   1.1.0

Também foram observados cabeçalhos com datas anteriores a alterações
registradas no próprio conteúdo, incluindo:

-   `03_ferimentos.md`
-   `05_cyberware.md`

### Risco

O controle de mudanças perde confiabilidade. Uma consulta automatizada
pode considerar um módulo desatualizado ou não perceber que houve
alteração posterior ao cabeçalho.

### Recomendação

Toda alteração em um módulo deve atualizar, quando aplicável:

1.  Campo `last_updated`.
2.  Campo `version`.
3.  Changelog do próprio módulo.
4.  Registro central de versionamento.
5.  Referências ao ruleset global, se a mudança afetar sua aplicação.

Não incrementar a versão global por qualquer correção editorial.
Diferenciar correção documental, alteração de módulo e mudança mecânica
global.

------------------------------------------------------------------------

# PARTE II --- MOTOR NARRATIVO

## 7. Critérios de avanço de cena não estão suficientemente alinhados

**Prioridade:** P1\
**Classificação:** Certeza quanto à diferença textual; provável quanto
ao impacto em execução.

As instruções N2, N3 e N5 tratam de elementos relacionados, mas não
definem uma taxonomia comum de progresso.

Foram identificados critérios diferentes entre `diretrizes_narrador.md`
e `motor_cena_1pager.md`:

-   Uma instrução considera a ausência de delta de plot por três turnos.
-   Outra considera a ausência de SHOW e de avanço do relógio.
-   N5 trata da iniciativa do NPC quando Ryan encerra um assunto,
    oferece tempo ou fica em silêncio.

Esses critérios não são equivalentes.

Uma resposta pode desenvolver a relação entre dois personagens sem
avançar o plot. Também pode apresentar uma decisão de NPC sem alterar o
estado geral da campanha.

### Recomendação

Separar explicitamente três categorias de progresso:

#### 7.1. Progresso relacional

Mudanças ou aprofundamentos na relação entre personagens: confiança,
intimidade, tensão, entendimento, limites, reconciliação ou descoberta
emocional.

#### 7.2. Progresso de personagem

Demonstração de personalidade, vontade própria, iniciativa, mudança de
postura, decisão ou reação significativa de um personagem.

#### 7.3. Progresso de campanha

Mudança no estado do mundo, resolução de objetivo, avanço de plano,
consequência, pressão externa ou aproximação de um evento relevante.

Uma cena de downtime ou intimidade pode avançar nos dois primeiros e
permanecer sem progresso de campanha. Isso não deve ser classificado
automaticamente como estagnação.

### Regra de projeto sugerida

O motor deve detectar repetição sem exigir que toda resposta produza
avanço de plot. A pressão externa deve surgir quando a cena realmente
perde função ou quando um relógio previamente estabelecido exigir
consequência --- não apenas porque os personagens estão em silêncio.

### Arquivos envolvidos

-   `sistema/diretrizes_narrador.md`
-   `sistema/motor_cena_1pager.md`

------------------------------------------------------------------------

## 8. N5 e N7 precisam de uma fronteira operacional mais clara

**Prioridade:** P1\
**Classificação:** Provável

N5 orienta que, quando Ryan encerra um assunto, oferece tempo ou fica em
silêncio, a vez passa a quem está presente, respeitando o `Quer agora`
do personagem.

Ao mesmo tempo, N5 proíbe fala obrigatória e atividade inventada.

N7 trata da reancoragem das prioridades do NOW depois de um arco de
downtime ou intimidade.

A intenção parece ser evitar que a campanha perca suas prioridades sem
interromper artificialmente uma cena íntima. Porém, não está
suficientemente claro como a reancoragem deve acontecer.

### Risco

A narradora pode interpretar a reancoragem como obrigação de introduzir
uma fala sobre o próximo objetivo da campanha, mesmo quando isso quebra
o contexto da cena.

### Recomendação

Esclarecer que a reancoragem é, primeiro, uma operação interna do
narrador.

Ela pode atualizar a consciência do estado da campanha sem exigir:

-   Fala de NPC sobre o próximo objetivo.
-   Interrupção da intimidade.
-   Novo conflito.
-   Atividade aleatória.
-   Mudança de local.

A transição deve acontecer por motivo ficcional ou quando o jogador
decidir avançar.

### Arquivo envolvido

-   `sistema/diretrizes_narrador.md`

------------------------------------------------------------------------

## 9. Critérios de anti-plateia diferentes por documento

**Prioridade:** P1\
**Classificação:** Certeza

Em `npc_agencia_cena.md` foram identificados limites diferentes:

-   Uma regra determina que o NPC aja após dois turnos apenas
    observando.
-   Outra estabelece o terceiro turno como referência para operações.

A diferença pode ser intencional, mas precisa estar declarada como regra
contextual, não como dois limites concorrentes.

### Recomendação

Definir critérios por tipo de cena:

  -----------------------------------------------------------------------
  Contexto                            Critério de agência
  ----------------------------------- -----------------------------------
  Operação                            O NPC age conforme função, risco,
                                      plano e janela tática.

  Cena social                         O NPC participa conforme posição
                                      social, vontade e assunto
                                      relevante.

  Intimidade                          O NPC age conforme personalidade,
                                      estado relacional, conforto e
                                      vontade própria.
  -----------------------------------------------------------------------

O contador de turnos deve funcionar como alerta de possível passividade,
não como ordem automática para inserir uma ação.

### Arquivo envolvido

-   `sistema/npc_agencia_cena.md`

------------------------------------------------------------------------

# PARTE III --- AUTONOMIA E CONSISTÊNCIA DE NPCs

## 10. O caso Valk: as regras existem, mas a execução não está funcionando

**Prioridade:** P1\
**Classificação:** Certeza quanto às instruções existentes; provável
quanto à causa do comportamento observado.

O cartão de vozes já contém instruções explícitas para evitar o problema
observado nas últimas cenas:

-   O NPC presente deve ter uma vontade própria quando a vez se abre.
-   O `Quer agora` deve orientar essa iniciativa.
-   A mesma quietude não deve ser repetida indefinidamente.
-   Não existe obrigação de falar em todo turno.
-   Não se deve inventar atividade, humor, conflito ou afeto apenas para
    variar a resposta.

O cartão da Valk também define que ela fica porque quer, cuida fazendo
pequenas coisas e possui interesses que não se limitam ao Mule.

Portanto, não parece faltar uma regra geral de autonomia.

### Hipóteses para a falha

1.  **Quer agora pouco operacionalizado:** a orientação existe, mas não
    oferece elementos suficientes para a narradora escolher uma
    iniciativa orgânica em cada contexto.
2.  **Excesso de interpretação restritiva:** a narradora pode estar
    priorizando as proibições de inventar sobre as permissões de
    demonstrar vontade e personalidade.
3.  **Repetição de padrões locais:** o modelo pode estar reproduzindo
    uma estrutura de resposta já consolidada no histórico da conversa,
    mesmo com instruções corretivas.

Essas hipóteses não são mutuamente exclusivas.

### Recomendação

Não acrescentar uma nova lista extensa de obrigações para Valk.

Revisar a operacionalização do `Quer agora`, deixando claro que ele
representa interesses e inclinações reais, não uma tarefa que precisa
ser cumprida mecanicamente.

A narradora deve poder escolher entre fala, ação, iniciativa de carinho,
humor, provocação, assunto cotidiano ou silêncio --- desde que a escolha
seja coerente com a personagem e com a cena.

O silêncio continua permitido. A repetição automática de silêncio sem
função não.

### Documentos envolvidos

-   `sistema/vozes.md`
-   `pulso_do_mundo/crew/valk.md`
-   `sistema/npc_agencia_cena.md`
-   `sistema/diretrizes_narrador.md`

------------------------------------------------------------------------

## 11. Atualização desigual entre cartão de vozes e pulso da Valk

**Prioridade:** P2\
**Classificação:** Certeza

O cartão de vozes apresenta atualização de 28/12/2026, enquanto o pulso
da Valk registra atualização de 03/08/2026.

O sistema define o cartão de vozes como referência para a fala e o
`Quer agora`, enquanto o pulso contém motivações, estado e eventos.

A diferença de datas não prova que o pulso esteja errado, mas recomenda
uma revisão de consistência.

### Recomendação

Verificar se o pulso ainda representa corretamente:

-   Estado atual do relacionamento.
-   Motivações ativas.
-   Eventos já resolvidos.
-   Ganchos futuros que continuam válidos.
-   Pessoas que estão efetivamente presentes na campanha.
-   Informações que deixaram de ser relevantes.

Não atualizar o pulso apenas para igualar datas. Atualizá-lo somente
após conferir o estado canônico.

------------------------------------------------------------------------

# PARTE IV --- REGRAS MECÂNICAS

## 12. House rules e simplificações MVP precisam ser identificadas com maior precisão

**Prioridade:** P2\
**Classificação:** A verificar

Alguns módulos apresentam resoluções simplificadas, mas não deixam
sempre evidente se são:

-   RAW resumido.
-   House rule aprovada.
-   Simplificação operacional MVP.
-   Decisão provisória.

Isso é especialmente importante porque o projeto usa os módulos como
referência de consulta durante a narração.

### Pontos que merecem conferência

  -----------------------------------------------------------------------
  Arquivo                 Ponto a revisar         Motivo
  ----------------------- ----------------------- -----------------------
  `02_combate.md`         Penalidade cumulativa   Confirmar se é regra
                          de −1 por tiro          RAW ou house rule.
                          adicional em ROF 2+     

  `02_combate.md`         Supressão descrita com  Definir quando cada
                          alternativas de         alternativa se aplica.
                          penalidade              

  `03_ferimentos.md`      Procedimento de ablação Confirmar a regra de
                          de SP                   mesa e sua relação com
                                                  o RAW.

  `04_armas.md`           Penalidades de alcance  Definir tabela
                          descritas genericamente operacional ou
                                                  referência ao
                                                  procedimento oficial.

  `09_veiculos.md`        Penalidade de disparo   Especificar os
                          em veículo em movimento critérios que
                                                  determinam o
                                                  modificador.

  `10_netrunning.md`      Resolução simplificada  Preservar o aviso de
                          de ações e ICE          que o módulo é MVP e
                                                  não substitui o sistema
                                                  completo.
  -----------------------------------------------------------------------

### Recomendação

Adicionar uma classificação explícita às regras relevantes:

-   `RAW`: regra oficial resumida.
-   `HOUSE`: regra própria aprovada para a campanha.
-   `MVP`: simplificação operacional aprovada.
-   `PROVISÓRIA`: decisão temporária, ainda não consolidada.

Não classificar automaticamente uma regra como RAW apenas porque ela
aparece em um documento chamado `regras_red`.

A conferência final deve ser feita contra a edição do livro e os DLCs
efetivamente adotados pela campanha.

------------------------------------------------------------------------

# PARTE V --- ARQUITETURA DOCUMENTAL

## 13. Duplicação de regras e ausência de fonte única

**Prioridade:** P1\
**Classificação:** Certeza

Regras semelhantes aparecem em vários documentos:

-   `diretrizes_narrador.md`
-   `motor_cena_1pager.md`
-   `npc_agencia_cena.md`
-   `logs/context_pack_atual.md`
-   `vozes.md`

A duplicação é útil quando um documento precisa carregar um resumo
operacional. O problema é permitir que o resumo se torne uma segunda
fonte normativa e evolua de forma independente.

### Recomendação

Estabelecer uma fonte canônica por assunto:

  -----------------------------------------------------------------------------------
  Assunto                             Fonte canônica
  ----------------------------------- -----------------------------------------------
  Hierarquia e integridade            `sistema/regras_red/00_integridade_regras.md`

  Mecânica RAW resumida               `sistema/regras_red/`

  House rules                         `sistema/house_rules/regras_campanha.md`

  Versionamento                       `sistema/versionamento_regras.md`

  Comportamento do narrador           `sistema/diretrizes_narrador.md`

  Agência dos NPCs                    `sistema/npc_agencia_cena.md`

  Consulta rápida do motor            `sistema/motor_cena_1pager.md`

  Voz, personalidade operacional e    `sistema/vozes.md`
  Quer agora                          

  Estado atual da campanha            `logs/context_pack_atual.md`

  Estado e motivações de NPCs         Arquivos de pulso correspondentes
  -----------------------------------------------------------------------------------

Os documentos de consulta devem resumir ou apontar para a fonte
canônica. Não devem criar uma versão alternativa da regra.

------------------------------------------------------------------------

# PARTE VI --- PLANO DE CORREÇÃO

## 14. Ordem recomendada

A revisão deve ser incremental, preservando o histórico e evitando
alterações desnecessárias.

  -----------------------------------------------------------------------
  Prioridade              Ação                    Resultado esperado
  ----------------------- ----------------------- -----------------------
  P0                      Unificar a hierarquia   Uma única autoridade
                          RAW × House Rules ×     normativa
                          fatos canônicos         

  P0                      Corrigir cutoff nas     Aplicação correta por
                          house rules             sessão

  P0                      Corrigir identificação  Registro histórico
                          do ruleset em combate   confiável

  P1                      Sincronizar versões e   Controle de mudanças
                          metadados               consistente

  P1                      Separar delta           Motor narrativo menos
                          relacional, de          ambíguo
                          personagem e de         
                          campanha                

  P1                      Harmonizar N2, N3, N5 e Critérios coerentes de
                          N7                      progressão

  P1                      Unificar critérios de   Agência contextual, sem
                          anti-plateia            contador mecânico

  P1                      Consolidar fontes       Menos divergência entre
                          canônicas               documentos

  P2                      Classificar RAW, HOUSE, Maior clareza mecânica
                          MVP e PROVISÓRIA        

  P2                      Revisar pulso da Valk   Estado atual coerente
                                                  com o cartão de vozes
  -----------------------------------------------------------------------

## 15. Sequência de implementação

### Etapa 1 --- Integridade normativa

Alterar somente:

-   `00_integridade_regras.md`
-   `instrucoes_projeto.md`
-   `versionamento_regras.md`
-   `house_rules/regras_campanha.md`
-   `02_combate.md`

Validar as referências cruzadas antes de encerrar.

### Etapa 2 --- Motor narrativo

Revisar:

-   `diretrizes_narrador.md`
-   `motor_cena_1pager.md`
-   `npc_agencia_cena.md`

Consolidar as definições de progresso, estagnação, iniciativa e
anti-plateia.

### Etapa 3 --- NPCs e estado

Revisar:

-   `vozes.md`
-   `pulso_do_mundo/crew/valk.md`
-   `context_pack_atual.md`

Preservar fatos canônicos e separar claramente estado atual, motivação,
histórico e possibilidade futura.

### Etapa 4 --- Auditoria mecânica

Revisar os módulos RED e classificar os procedimentos como RAW, HOUSE,
MVP ou PROVISÓRIA.

Não alterar números ou regras sem conferir a fonte oficial ou uma
decisão registrada da campanha.

### Etapa 5 --- Testes

Executar pelo menos três testes:

1.  **Combate:** verificar se a narradora identifica corretamente o
    ruleset e aplica os procedimentos.
2.  **Cena social:** verificar iniciativa de NPCs sem transformar
    participação em obrigação mecânica.
3.  **Cena íntima:** verificar autonomia, personalidade, variação e
    continuidade sem introduzir pressão de plot artificial.

------------------------------------------------------------------------

## 16. Critérios de aceite

A revisão poderá ser considerada concluída quando:

-   [ ] Todos os documentos apresentam a mesma hierarquia normativa.
-   [ ] O cutoff por sessão corresponde ao versionamento central.
-   [ ] O ruleset registrado nos resumos é o correto.
-   [ ] Versões e datas dos módulos estão sincronizadas.
-   [ ] RAW, HOUSE, MVP e PROVISÓRIA são distinguíveis.
-   [ ] N2, N3, N5 e N7 usam definições compatíveis.
-   [ ] Progresso relacional não é confundido com progresso de campanha.
-   [ ] O silêncio de NPC continua permitido, sem repetição automática.
-   [ ] A iniciativa dos NPCs decorre de personalidade, estado e
    contexto.
-   [ ] O context pack não cria regras independentes das fontes
    canônicas.
-   [ ] Nenhuma alteração documental modifica fatos canônicos sem
    autorização.
-   [ ] Os testes de combate, cena social e cena íntima não revelam
    novas contradições.

------------------------------------------------------------------------

## 17. Conclusão

O projeto não precisa de uma reformulação completa. A organização entre
regras mecânicas, house rules, fichas, estado da campanha e diretrizes
narrativas já oferece uma boa base.

O trabalho prioritário é eliminar contradições, definir fontes canônicas
e tornar os critérios narrativos mais precisos.

O caso Valk é um exemplo importante: as instruções de autonomia já
existem, mas a execução ainda apresenta repetição e passividade.
Acrescentar mais proibições provavelmente aumentaria a rigidez. A
correção deve melhorar a interpretação das regras existentes e a
operacionalização da vontade dos NPCs.

**Recomendação final:** executar primeiro as correções P0 e P1, sem
tocar no cânone narrativo. Em seguida, validar o resultado em cenas de
naturezas diferentes. Só depois decidir se alguma regra adicional é
realmente necessária.

------------------------------------------------------------------------

## 18. Referências do repositório

Branch analisado: `feature/linha-estavel`

-   `sistema/regras_red/00_integridade_regras.md`
-   `sistema/instrucoes_projeto.md`
-   `sistema/versionamento_regras.md`
-   `sistema/house_rules/regras_campanha.md`
-   `sistema/diretrizes_narrador.md`
-   `sistema/motor_cena_1pager.md`
-   `sistema/npc_agencia_cena.md`
-   `sistema/regras_red/02_combate.md`
-   `sistema/regras_red/03_ferimentos.md`
-   `sistema/regras_red/04_armas.md`
-   `sistema/regras_red/05_cyberware.md`
-   `sistema/regras_red/09_veiculos.md`
-   `sistema/regras_red/10_netrunning.md`
-   `sistema/vozes.md`
-   `pulso_do_mundo/crew/valk.md`
-   `logs/context_pack_atual.md`
