# Patch — `sistema/set_lugares.md`

## 1. Atualizar a tabela “Onde achar”

Substituir a tabela atual por:

| Pessoa | Tags |
| ------ | ---- |
| Ryan | `mule` · `oficina` (no Pack) · `deposito_ryan` (só quando ele revela; não é tag antes) |
| Valk | `mule` · `tenda` · em NC, `mule` |
| Alex | `bar_nia` · `skate_nia` · `canto_alex` |
| Jax | `stand_jax` · `barraca_echo` · `mesa_stitch` |
| Reina | `quarto_reina` · `mesa_stitch` · `treino_reina` |
| Stitch | `mesa_stitch` · `cozinha_stitch` · `troca_nadia` |
| Echo | `sala_echo` · `barraca_echo` · `uncredited` |
| Leopold | `uncredited` · `cozinha_mara` · `pista_leo` |
| Kaz | `stick` · `oficina_rua` · `motel` |
| Mara | `estufa` · `refeitorio` · `tenda` |
| Elias | `refinaria` · `destilaria` · `refeitorio` |
| Tomas | `refinaria` · `estufa` · `oficina` |

## 2. Corrigir o cartão `oficina`

No cartão `oficina · usinagem / forja`, substituir a linha antiga da olaria:

> Olaria (E019): não está montada. Spec e beat de oficina em [projetos_ryan.md](../logs/projetos_ryan.md). Não inventar forno, terra no chão nem tabuleiro antes de abrir esse arquivo.

Por:

> **Olaria:** cinco câmaras, concluída e operacional desde a sessão 034. É uma instalação do Pack, não uma extensão privada de Ryan. A técnica foi deixada com o Pack; membros do grupo podem produzir e aperfeiçoar peças por tentativa e erro. O defumador e o secador de alimentos podem ser usados quando a forja está ligada. Não exigir Ryan como operador nem narrar produção específica sem confirmação no pulso/registro. Histórico e construção: [downtime_ryan.md](../logs/downtime_ryan.md).

## 3. Acrescentar os cartões da estufa e da refinaria

Inserir após o cartão `oficina` e antes de `garagem`:

### estufa · cultivo e ciclo biológico

Nome: estufa do Pack  
Onde: Pack · área de cultivo  
Quem usa: Mara e membros do Pack envolvidos no cultivo  
O que É: instalação de cultivo/hidroponia integrada ao Badlands Node. Dá suporte ao ciclo biológico, água e produção de insumos vegetais.  
O que NÃO é: a cozinha comunitária da Mara em Night City, nem a destilaria ou a refinaria.  
Responsabilidade: **Mara é a responsável operacional pelo cultivo, hidroponia e ciclo biológico/água**. Tomas responde pelo suporte mecânico quando necessário. A equipe executa a rotina e resolve os ajustes ordinários sem depender de Ryan.  
Estado: operação corrente sob responsabilidade de Mara e da equipe do Pack. A estufa não fica parada quando Ryan está ausente. Colheitas, rendimentos, expansões ou falhas específicas devem constar no pulso/registro do Badlands Node.  
Props: canteiros, recipientes de cultivo, tubulações e componentes do sistema de água/bio já estabelecidos em cena. Não acrescentar equipamentos específicos sem registro.  
Quem mexe: Mara coordena; membros do Pack podem executar tarefas de rotina. Tomas presta apoio mecânico quando necessário.  
Porta: fechada por padrão. A nota de saída nomeia quem está presente; carregar a tag não coloca Mara ou Tomas automaticamente na cena.

### refinaria · processamento

Nome: refinaria do Pack  
Onde: Pack · área de processamento  
Quem usa: Elias e membros do Pack designados para processamento  
O que É: instalação de processamento/refino de insumos e combustíveis do Pack. É distinta da destilaria.  
O que NÃO é: a destilaria, a forja do Tio Gringo ou a oficina mecânica do Rusty.  
Responsabilidade: **Elias é o responsável operacional e técnico pelo refino e processamento químico**. Tomas responde pelo suporte mecânico, manutenção e logística. A equipe mantém a rotina sem depender de Ryan.  
Estado: frente operacional do Pack, conduzida por Elias e sua equipe. A refinaria continua funcionando durante a ausência de Ryan. Rendimentos, lotes, combustível produzido ou capacidade específica devem estar registrados no estado do Badlands Node/economia.  
Props: equipamentos e recipientes de processamento já estabelecidos em cena. Não inventar maquinário, escala ou estoque.  
Quem mexe: Elias coordena o processamento; Tomas dá suporte mecânico quando necessário.  
Porta: fechada por padrão. A nota de saída nomeia quem está presente; carregar a tag não coloca Elias ou Tomas automaticamente na cena.

## 4. Acrescentar a destilaria como local distinto

Inserir logo depois do cartão `refinaria`:

### destilaria · produção química

Nome: destilaria do Pack  
Onde: Pack · área de produção  
Quem usa: Elias e membros do Pack designados  
O que É: instalação de destilação e produção química do Pack. Não deve ser confundida com a refinaria, embora ambas estejam sob a competência técnica de Elias.  
O que NÃO é: a refinaria, a olaria ou a forja.  
Responsabilidade: **Elias é o responsável operacional pela destilaria e conduz seus ciclos com autonomia**, com apoio da equipe quando necessário. Ryan não precisa permanecer no Pack para a produção acontecer.  
Estado: destilaria em operação sob responsabilidade de Elias. A continuidade da produção não depende da presença de Ryan. Resultados de ciclos, rendimentos ou lotes específicos exigem registro posterior.  
Props: componentes e recipientes da destilaria já estabelecidos em cena. Não inventar novos equipamentos ou lotes.  
Quem mexe: Elias; apoio do Pack quando necessário.  
Porta: fechada por padrão. A nota de saída nomeia quem está presente.

## 5. Autonomia operacional e limite deste arquivo

Mara, Elias e Tomas **já estão integrados ao Pack**. “Recrutas” pode permanecer nos nomes antigos dos arquivos por compatibilidade de caminho, mas não deve descrever o status atual nem justificar avaliação inicial ou integração pendente.

- **Mara:** responsável operacional pela estufa, hidroponia e ciclo biológico/água.
- **Elias:** responsável operacional pela refinaria/processamento e pela destilaria.
- **Tomas:** responsável por mecânica, manutenção e logística de suporte às instalações.

As equipes executam o trabalho cotidiano, resolvem problemas rotineiros e mantêm as instalações funcionando sem pedir autorização ou supervisão de Ryan a cada etapa. Tomas pode atuar transversalmente onde houver necessidade mecânica; isso não o torna responsável pelo processo químico ou biológico.

**A ausência de Ryan não congela o Pack.** As instalações continuam em atividade e podem apresentar progresso, produção, manutenção, ajustes e problemas por iniciativa dos responsáveis. Ryan é colaborador dos projetos, não gerente indispensável nem gargalo operacional.

Este arquivo define locais, responsáveis e uso em cena. O pulso do Pack e o registro do Badlands Node documentam produção, colheitas, lotes, falhas, melhorias, consumo e necessidades. Não inventar números ou resultados específicos sem registro, mas também não narrar as instalações como abandonadas ou à espera de Ryan.

Mudanças extraordinárias de escala, risco, recursos ou direção continuam sujeitas às decisões do Pack/Reyes. A rotina operacional, não.

## Notas de integração

- Atualizar `pulso_do_mundo/pack_badlands/recrutas.md` (nome de arquivo legado) para refletir a equipe já integrada e autônoma; remover linguagem de avaliação inicial ou integração pendente.
- Atualizar o documento de estado do **Badlands Node** (referenciado na `event_queue.md` como E007) para separar estufa/ciclo biológico, refinaria e destilaria, e registrar o estágio real de cada um.
- Não usar `set_lugares.md` como fonte de rendimento, estoque ou progresso diário; esses dados pertencem ao pulso/registro do Node e à `economia.md` quando houver estoque confirmado.
- Não confundir Elias, o recruta do Pack, com Dr. Elias Vossler, o cientista desaparecido da Biotechnica.
- Não há personagem chamado Marcos confirmado nos registros consultados; os três recrutas trazidos por Ryan e Valk de Night City são **Mara, Elias e Tomas**.
