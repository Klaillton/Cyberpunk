# Patch — `board/arco_ativo.md`

**Base:** `feature/linha-estavel` (arquivo consultado em 30/12/2026)  
**Aplicar sobre:** `board/arco_ativo.md`  
**Referência de estado:** sessão 036 concluída; próxima sessão 037; ~11/08/2026, tarde, tenda do Pack.

> Patch incremental. Não substituir o arquivo inteiro: preservar as regras genéricas das seções 0–2, o modelo de camadas, o protocolo off-screen e as regras de voz da seção 7.1. Aplicar somente as substituições abaixo e revisar as referências cruzadas.

## 1. Cabeçalho

Substituir a linha de atualização por:

`**Atualizado:** ~11/08/2026 (pós-036) · sessão vigente **036** · próxima **037**`

## 2. Seção 3 — substituir integralmente

Substituir desde `## 3. L1 — Arco em foco agora:` até imediatamente antes de `## 4. L0 — AGENDA sugerida`.

### 3. L1 — Arco em foco agora: semana de despedida no Pack

| Campo | Valor |
| ----- | ----- |
| **ID** | E015 resolvido. Debrief Reyes feito. E019 olaria concluída. A semana de despedida é a prioridade curta; não é um evento com resultado predeterminado. |
| **Fase** | ~11/08/2026, tarde. Tenda do Pack. Conversas com Sasha e Lira feitas; esclarecimento com Valk sobre a porta de NC concluído. |
| **Local do PC** | Tenda do Pack. Ryan e Valkirya. Porta fechada. |
| **Objetivo do arco** | Dar espaço à semana de despedida que Ryan escolheu. A partida ao fim da semana é decisão dele; ninguém cobra nem transforma a permanência em obrigação. |
| **Fora de foco (1 linha)** | Canal reserva Kaz/Sparrow existe, mas não foi usado; Steel sem contato e sem custo escrito; BT latente; E020 continua conceito; base militar fora; não reabrir debrief, caixa 101, canyon ou SOP Condor. |

### 3.1 Batidas possíveis (ordem flexível)

| # | Batida | Gatilho típico | Resultado possível (exemplos) |
| - | ------ | -------------- | ----------------------------- |
| B1 | Semana de despedida | Ryan decide com quem e como passa o tempo | Encontros ou conversas com pessoas do Pack, sem cerimônia obrigatória |
| B2 | Tempo no Pack | Ryan circula ou permanece na tenda | Rotina e pessoas já presentes no local; sem criar atividade para preencher silêncio |
| B3 | Canal reserva | Ryan decide usar o canal | Mensagem no servidor; Kaz/Sparrow conforme estado já escrito. Não chamar espontaneamente na tenda |
| B4 | Partida | Ryan decide partir, ao fim da semana ou antes | Se nomear destino já escrito, viagem limpa até ele (N9). Sem job, emboscada ou pane inventados |
| B5 | Rede NC | Depois da chegada e conforme destino/nota | Crew, safehouse e E011 apenas quando o NOW e os gatilhos permitirem |

As batidas são possibilidades, não uma sequência obrigatória. Não criar uma despedida formal coletiva nem decidir por Ryan quem ele visita.

### 3.2 Default se idle (PC não puxa)

Ordem flexível — usar no máximo uma coisa orgânica por bloco de idle. Não transformar a lista em agenda que NPCs precisam cumprir.

1. **Tenda:** Valk pode trazer uma vontade ou assunto próprio do Quer agora. Sem repetir o esclarecimento da porta NC.
2. **Pack:** se Ryan sair, pessoas que já estejam no local podem falar ou seguir sua rotina. Não convocar NPCs para uma despedida coletiva.
3. **Semana:** o tempo pode avançar quando a ficção e a decisão do jogador justificarem. Não saltar automaticamente para o fim da semana.
4. **Partida:** ninguém cobra. Não oferecer ultimato, prazo imposto ou chamado externo para forçar a saída.

### 3.3 Off-screen agora — canais e pessoas relevantes

| NPC / canal | Onde | O que está fazendo | Por que sem resposta (ainda) | Relógio | Como Ryan percebe | Default se idle |
| ----------- | ---- | ----------------- | ---------------------------- | ------- | ----------------- | ----------------- |
| **Kaz “The Broker”** | Night City, escondido | Canal reserva com Ryan e Sparrow; não ofereceu job pelo retorno | Ryan ainda não usou o canal nesta fase | Quando Ryan conectar no servidor | Mensagem no canal reserva | Não puxar para a estrada nem para a tenda |
| **Lina “Sparrow” Park** | Night City | Participou do hop e está no canal reserva | Não está no Pack; sem contato novo desde então | Quando houver conexão no servidor | Mensagem no canal reserva | Não tratar Sparrow como drone, Agent ou protocolo |
| **Marcus “Steel” Rivera** | Night City | Sem contato | Fora do canal reserva; motivo e custo não escritos | Indefinido | Somente contato plausível futuro | Não inventar motivo, cobrança ou consequência |
| **Crew NC** (Alex, Reina, Stitch, Jax, Echo, Leopold) | Night City, off-screen | Cada um em sua rotina; não estão reunidos à espera | Ryan ainda não ocupou a safehouse | Até o NOW ser a casa | Apenas por canal/encontro plausível depois da chegada | Não puxar para a estrada, tenda ou cena do Pack |
| **Pack** (Reyes, Tio Gringo, Node e demais) | Badlands | Rotina. Olaria de cinco câmaras operacional; técnica de peças com o Pack. Primeiro ciclo da destilaria sob Elias | Ryan está na tenda; não há debrief pendente | Conforme a semana de despedida avança | Se Ryan for ao local ou alguém cruzar com ele de forma plausível | Não cobra a partida nem cria cerimônia |
| **Sasha e Lira** | Pack | Conversas de despedida com Ryan já ocorreram; residual positivo | Não há conversa pendente definida | Durante a semana, se houver novo encontro | Presença física ou encontro plausível | Não repetir as conversas de 036 nem presumir novo assunto |

**Nota de conhecimento (F10):** somente Ryan e Valk conhecem o conteúdo privado do esclarecimento sobre a porta de NC. Sasha e Lira conhecem apenas o que foi dito a cada uma nas respectivas conversas. Não lhes atribuir conhecimento da conversa privada entre Ryan e Valk.

### 3.4 O que não fazer neste arco

- Não reabrir a caixa 101, o chip lacrado, o canyon ou o debrief já concluído.
- Não reabrir o SOP do Condor como tutorial.
- Não transformar a semana de despedida em obrigação, missão ou cerimônia coletiva.
- Não decidir que Ryan visitará determinada pessoa, partirá em data fixa ou ocupará a safehouse.
- Não puxar Kaz, Sparrow ou Steel para a cena sem iniciativa ou gatilho plausível.
- Não narrar a safehouse nem reunir a crew antes de o NOW ser a casa.
- Não usar a porta de NC como conflito reaberto: o esclarecimento com Valk foi concluído.
- Não atribuir a Sasha/Lira conhecimento da conversa privada entre Ryan e Valk.
- Não inventar raid Cutter, retaliação Biotechnica, job, emboscada ou pane para movimentar o arco.

## 3. Seção 4 — substituir a tabela de AGENDA

A tabela atual contém itens antigos (debrief Reyes, canal reserva e folga até janela). Substituir por:

| # | Gancho com conteúdo | Quem age se idle | Ação concreta |
| - | ------------------- | ---------------- | ------------- |
| 1 | Semana de despedida | Pessoas do Pack já presentes; Valk quando estiver com Ryan | Uma interação orgânica, sem discurso formal e sem convocar todos |
| 2 | Tempo no Pack | Rotina do Pack | O Pack segue sua rotina; não inventar evento para preencher o tempo |
| 3 | Partida ao fim da semana | Ninguém | A partida continua sendo decisão de Ryan; não cobrar nem forçar |

Manter a observação de que o `context_pack_atual.md` é a fonte de verdade da cena L0 e vence divergências de AGENDA.

## 4. Seção 5 — atualizar somente a linha Pack / casas / Node / olaria

Substituir:

`| Pack / casas / Node / olaria | Autonomia crescente; Ryan pode voltar depois de NC |`

Por:

`| Pack / casas / Node / olaria | Autonomia crescente; olaria operacional e técnica transferida ao Pack; casas e Node continuam em seus próprios estados; Ryan pode voltar depois de NC |`

Manter as demais frentes sem alteração, salvo correções que venham de seus respectivos documentos.

## 5. Seção 7.0 — substituir a tabela de estado emocional

Substituir a tabela atual por:

| Quem | Onde está na cabeça | O que já aconteceu | Próximo passo orgânico |
| ---- | ------------------- | ----------------- | ---------------------- |
| **Valk** | Residual íntimo alto; tenda, 11/08 tarde | Semana de despedida escolhida; conversas de Ryan com Sasha/Lira feitas; esclarecimento privado sobre a porta NC concluído | Tempo na tenda ou rotina própria; não reabrir a porta como conflito nem cobrar a partida |
| **Lira** | Residual positivo | Conversa de despedida com Ryan no pátio; convite futuro em NC como amigos esclarecido no limite do que ela ouviu | Pode ter fala própria em novo encontro, sem repetir a conversa de 036 |
| **Sasha** | Residual positivo | Conversa de despedida com Ryan na oficina; reconheceu que o convite era dele e que não atravessaria o meio do casal | Pode ter fala própria em novo encontro, sem saber o conteúdo privado da conversa Ryan/Valk |

**Importante:** não alterar a seção 7.1 de regras de voz e ramos apenas para refletir o estado atual. As regras são estruturais; a tabela acima registra o estado pontual.

## 6. Referências e consistência cruzada

Atualizar a referência de resumo da sessão, se houver referência direta à sessão 034 como estado mais recente, para incluir `sessao_resumo_036.md`.

Revisar as referências de status abaixo, sem duplicar o conteúdo detalhado:

- `logs/context_pack_atual.md`: fonte de verdade do NOW e da AGENDA L0; estado atual é 11/08 tarde, tenda, semana de despedida.
- `logs/handoff_atual.md`: abertura da sessão 037; não reabrir assuntos encerrados.
- `event_queue.md`: fonte L2; não duplicar eventos ou transformar E001/E006/E008/E011/E020 em gatilhos imediatos.
- `logs/projetos_ryan.md`: E019 concluído; E020 conceito não apresentado.
- `logs/downtime_ryan.md`: registro factual da construção da olaria na sessão 034.
- `sistema/set_lugares.md`: cartão da oficina precisa deixar de dizer que a olaria não está montada.
- `relacionamentos/faccao_relacionamentos.md` e fichas de NPC: preservar a separação de conhecimento da conversa privada Ryan/Valk.

### Validação antes de concluir

- [ ] Cabeçalho aponta para sessão 036 concluída / 037 próxima.
- [ ] Arco L1 é a semana de despedida, sem objetivo obrigatório.
- [ ] Nenhuma batida decide ações ou destinos de Ryan.
- [ ] Kaz/Sparrow/Steel não são puxados sem gatilho.
- [ ] Sasha e Lira não sabem a conversa privada Ryan/Valk.
- [ ] Olaria consta como operacional; destilaria permanece sob Elias.
- [ ] Safehouse e crew NC continuam fora da cena até o NOW ser a casa.
- [ ] Seções estruturais 0–2 e regras de voz 7.1 foram preservadas.
- [ ] `context_pack_atual.md` continua sendo a autoridade da cena atual.
