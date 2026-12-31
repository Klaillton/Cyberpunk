# Patch — `sistema/registro_arquivos.md`

**Base consultada:** `Klaillton/Cyberpunk`, branch `feature/linha-estavel`  
**Objetivo:** corrigir o mapa de responsabilidades e as referências de estado sem antecipar a auditoria final da árvore.  
**Tipo:** patch incremental. Não substituir o arquivo inteiro.

## 1. Corrigir a tabela “Guia de Consulta Cruzada”

Substituir as linhas correspondentes pelas seguintes:

| Preciso de… | Arquivo principal | Arquivos relacionados |
| ----------- | ----------------- | --------------------- |
| Estado narrativo atual (NOW/L0: data, local, pessoas presentes, estado da cena) | `logs/context_pack_atual.md` | `logs/handoff_atual.md`, `sistema/fatos_duros.md` |
| Estado detalhado da campanha / histórico consolidado | `board/board_campanha.md` | `logs/context_pack_atual.md`, `consequencias/consequencias_persistentes.md`, resumos de sessão |
| Resumo rápido para início de sessão | `logs/context_pack_atual.md` | `logs/handoff_atual.md`, `sistema/fatos_duros.md`, `sistema/vozes.md` |
| Continuidade e ordem de boot em chat novo | `logs/handoff_atual.md` | `logs/context_pack_atual.md`, `sistema/fatos_duros.md`, `sistema/vozes.md`, último resumo |
| Impactos permanentes efetivamente ocorridos | `consequencias/consequencias_persistentes.md` | `logs/sessao_resumo_*.md`, `board/board_campanha.md` |
| Reputação com facções/NPCs | `reputacao.md` | `relacionamentos/faccao_relacionamentos.md`, `facoes/` |
| Exposição / perseguição | `heat.md` | `event_queue.md`, `consequencias/consequencias_persistentes.md`, `sistema/echo_exposicao.md` |
| Eventos ativos, pendentes e potenciais | `event_queue.md` | `board/arco_ativo.md`, `logs/context_pack_atual.md` (NORTE/AGENDA), `heat.md` |
| Arco em foco (L1) + NPCs off-screen | `board/arco_ativo.md` | `logs/context_pack_atual.md` (NORTE/AGENDA), `event_queue.md` |
| Situação financeira, dinheiro e estoque | `economia.md` | `logs/downtime_ryan.md`, `board/board_campanha.md` |
| Ideias e especificações dos projetos do Ryan | `logs/projetos_ryan.md` | `logs/downtime_ryan.md` (execução realizada), `event_queue.md` (eventos associados) |

**Regra de precedência a acrescentar logo após a tabela:**

> **NOW/L0:** `logs/context_pack_atual.md` é a fonte de verdade da cena atual. O handoff orienta a retomada e o boot; não substitui o pack.  
> **L1:** `board/arco_ativo.md` organiza o arco em foco e o off-screen, subordinado ao NOW do pack.  
> **Estado consolidado:** `board/board_campanha.md` é visão detalhada/histórica da campanha; não deve ser usado para contradizer o NOW do pack.  
> **Histórico:** `logs/chats/` serve apenas para consulta histórica e confirmação de fatos ainda não resolvidos em fontes canônicas. Não é fonte de estado atual nem entra no boot.

## 2. Corrigir as descrições de fontes específicas

### 2.1 Consequências persistentes

Na linha “Impactos permanentes de eventos passados”, deixar explícito que o arquivo registra consequências efetivas, não possibilidades, hipóteses ou eventos ainda pendentes.

Texto recomendado para a finalidade:
`Impactos persistentes efetivamente ocorridos e confirmados. Não registrar potenciais da event_queue como consequências consumadas.`

### 2.2 Event queue

Na linha “Eventos pendentes no mundo”, manter `event_queue.md` como fonte de verdade da fila L2. Acrescentar:
- Evento potencial não equivale a evento ativado.
- Heat não ativa automaticamente uma retaliação.
- Evento concluído deve ser fechado na fila e refletido nos arquivos de estado pertinentes.
- Não copiar a fila inteira para o context pack; o pack mantém apenas o NORTE/AGENDA relevante ao NOW.

### 2.3 Economia

Na linha “Situação financeira”, explicitar que `economia.md` é a fonte de verdade tanto para dinheiro quanto para estoque/lotes. O loadout corporal e os itens efetivamente equipados continuam nas fichas/loadout pertinentes.

**Dependência de integração:** a revisão proposta de `economia.md` acrescenta P008 — braço cibernético de Reaper, recuperado por Ryan na sessão 011 e guardado na oficina do Pack, ainda sem modificação registrada. Não descrever P008 como instalado, operacional, desmontado ou avaliado em eddies. Não confundir com P003 (lote genérico de chrome/componentes da Torre).

### 2.4 Projetos Ryan versus downtime

Manter a distinção:
- `logs/projetos_ryan.md`: SoT de ideias, escopo e especificações dos projetos; não é boot nem diário de execução.
- `logs/downtime_ryan.md`: registro do que Ryan efetivamente fez durante downtime.
- `event_queue.md`: acompanha eventos/projetos que exigem acompanhamento de mundo; não substitui a especificação técnica.

**Dependência de integração:** a versão revisada de `projetos_ryan.md` registra E019 (olaria) como concluído na sessão 034. Até essa versão ser integrada, a cópia atual no GitHub ainda descreve E019 como plano não iniciado. Não usar a descrição antiga como estado vigente depois da integração.

### 2.5 Set de lugares

Manter `sistema/set_lugares.md` como planta curta dos lugares recorrentes e cartões de cena, não como fonte de estado global.

**Dependência de integração:** atualizar o cartão `oficina` para refletir a olaria de cinco câmaras concluída e operacional. O cartão atual ainda diz que a olaria não está montada e aponta para uma especificação antiga. A especificação/projeto não deve sobrescrever o estado efetivamente estabelecido em sessão 034.

### 2.6 Chats e resumos

A linha de `logs/chats/` já esclarece que conversas exportadas não são cânone nem boot. Acrescentar à regra geral:
- `logs/sessao_resumo_*.md` são registros históricos de sessão e evidência para reconstrução; não substituem o snapshot atual.
- Para o estado atual, consultar primeiro o context pack.
- Consultar chats apenas quando houver uma dúvida factual que não esteja resolvida nos arquivos canônicos ou nos resumos.

## 3. Corrigir “Arquivos de Estado do Mundo”

Atualizar as descrições e relações desta tabela:

| Arquivo | Status | Finalidade | Consultar junto com |
| ------- | ------ | ---------- | ------------------- |
| `logs/context_pack_atual.md` | Ativo · tier-0 | Fonte de verdade do NOW/L0, NORTE, AGENDA e MOTOR | `sistema/fatos_duros.md`, `sistema/vozes.md`, `logs/handoff_atual.md` |
| `logs/handoff_atual.md` | Ativo | Continuidade colável e instrução de retomada/boot | context pack, fatos duros, vozes, último resumo |
| `board/board_campanha.md` | Ativo · referência detalhada | Visão consolidada/histórica da campanha; não substitui o NOW | context pack, consequências, resumos |
| `board/arco_ativo.md` | Ativo · L1 | Arco em foco e estado off-screen | context pack (NORTE/AGENDA), event_queue |
| `sistema/fatos_duros.md` | Ativo | Fatos estáveis e limites de conhecimento | context pack, fichas/fontes indicadas |
| `sistema/vozes.md` | Ativo | Vozes e “Quer agora” dos personagens | context pack; não é fonte de estado |
| `reputacao.md` | Ativo | Reputação por facção/NPC | faccao_relacionamentos, facoes |
| `heat.md` | Ativo | Exposição e perseguição | event_queue, echo_exposicao |
| `event_queue.md` | Ativo · L2 | Fila de eventos ativos, pendentes e potenciais | arco_ativo, context pack, heat |
| `economia.md` | Ativo | Dinheiro, estoque e lotes | downtime_ryan, board |
| `consequencias/consequencias_persistentes.md` | Ativo | Consequências persistentes efetivas | resumos de sessão, board |

## 4. Corrigir “Observações Gerais”

Substituir a afirmação de que o board é um dos arquivos mais críticos de estado atual por uma separação explícita:

- **NOW/L0:** `logs/context_pack_atual.md`.
- **Retomada/boot:** `logs/handoff_atual.md`, respeitando a ordem de leitura definida nele.
- **Fatos estáveis:** `sistema/fatos_duros.md`.
- **Vozes:** `sistema/vozes.md`.
- **Arco L1:** `board/arco_ativo.md`.
- **Fila L2:** `event_queue.md`.
- **Consequências efetivas:** `consequencias/consequencias_persistentes.md`.
- **Dinheiro e estoque:** `economia.md`.
- **Histórico:** resumos de sessão e chats, sem substituir fontes de estado atuais.

Manter `board/board_campanha.md` como arquivo relevante para visão consolidada, histórico e consulta detalhada, mas não como autoridade do NOW.

## 5. Não alterar ainda a árvore estrutural

A seção `## Estrutura Geral do Projeto` deve permanecer provisória nesta revisão.

**Não** atualizar a árvore com base apenas na árvore copiada no próprio registro. A auditoria estrutural será uma etapa final do guia de integração e deverá:
1. Obter uma listagem real do repositório na branch `feature/linha-estavel`.
2. Comparar diretórios e arquivos reais com a árvore documentada.
3. Identificar itens ausentes, obsoletos, renomeados, não indexados ou duplicados.
4. Validar os caminhos e referências cruzadas.
5. Atualizar a árvore e o mapa de consulta apenas após essa comparação.

Isso evita afirmar que a árvore foi verificada quando ainda não foi feita a leitura integral do repositório.

## 6. Pontos de consistência detectados na leitura atual

Estes pontos devem ser tratados na integração dos respectivos arquivos; o registro não deve perpetuar as versões antigas:

| Arquivo | Estado encontrado no GitHub | Ajuste já preparado / necessário |
| ------- | --------------------------- | ------------------------------- |
| `logs/context_pack_atual.md` | NOW da sessão 036, tenda, 11/08 tarde | Patch de precedência e F10 já preparado |
| `logs/handoff_atual.md` | Snapshot 036; linha Cutter ainda sugere vigilância; braço de Reaper ausente | Patch de handoff preparado |
| `economia.md` | Estoque P001–P007; braço de Reaper ausente | Patch P008 preparado |
| `event_queue.md` | Cabeçalho pós-030; E008 ainda “em andamento”; E019 ainda plano | Versão revisada preparada |
| `logs/projetos_ryan.md` | E019 ainda plano e não construído | Versão revisada preparada |
| `sistema/set_lugares.md` | Cartão oficina diz que olaria não está montada | Corrigir para estado concluído/operacional |
| `board/arco_ativo.md` | Cabeçalho e foco ainda apontam sessão 034 | Patch incremental preparado |
| `board/board_campanha.md` | Estado e última atualização anteriores à sessão 036 | Revisar em etapa própria; não tratar como autoridade do NOW |
| `consequencias/consequencias_persistentes.md` | Verificado até sessão 033 | Patch incremental preparado |

**Importante:** os patches e versões acima são propostas locais de revisão. Não afirmar que já foram integrados ao GitHub. Ao integrar, atualizar esta tabela ou removê-la, para que o registro não se torne um segundo changelog permanente.

## 7. Referências cruzadas a conferir após a integração

- `logs/context_pack_atual.md` ↔ `logs/handoff_atual.md` ↔ `sistema/fatos_duros.md` ↔ `sistema/vozes.md`.
- `board/arco_ativo.md` ↔ `event_queue.md` ↔ `consequencias/consequencias_persistentes.md`.
- `economia.md` ↔ `logs/downtime_ryan.md` ↔ `logs/projetos_ryan.md`.
- `sistema/set_lugares.md` ↔ `logs/projetos_ryan.md` (cartão da oficina e olaria).
- `sistema/registro_arquivos.md` ↔ todos os caminhos da árvore real (auditoria final).

## 8. Recomendações para o guia mestre de integração

Adicionar este arquivo à etapa final, depois de integrar os demais patches:
- Aplicar as correções de responsabilidade e precedência deste patch.
- Atualizar descrições de `economia`, `event_queue`, `projetos_ryan`, `set_lugares` e `consequencias` conforme o estado efetivamente integrado.
- Executar a auditoria real da árvore do GitHub antes de atualizar `## Estrutura Geral do Projeto`.
- Validar todos os links relativos e nomes de arquivos.
- Remover a seção temporária “Pontos de consistência detectados” depois de concluída a integração, ou convertê-la em nota de manutenção com data e escopo claros.
