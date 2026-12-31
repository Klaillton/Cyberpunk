# Guia de Integração — Cyberpunk RED

**Branch de referência:** `feature/linha-estavel`  
**Base analisada:** ZIP recebido em 30/12/2026  
**Estado de referência da campanha:** sessão 036 concluída; próxima sessão 037; aproximadamente 11/08/2026, tarde.  
**Status deste guia:** rascunho de integração — inventário e decisões preliminares registrados; auditoria cruzada ainda em andamento.  
**Escopo:** instruir a integração manual pelo usuário. Este guia não autoriza nem pressupõe alterações automáticas no repositório.

---

## 0. Princípios obrigatórios

1. `plans/` é staging e fonte das propostas preparadas. Não é, por si só, a árvore canônica da campanha.
2. Os arquivos oficiais presentes no ZIP são a base de comparação. Não sobrescrever os originais durante a revisão.
3. Distinguir rigorosamente: substituição integral, patch incremental, novo documento e plano de referência/histórico.
4. Não aplicar dois patches concorrentes para o mesmo destino. Para `set_lugares.md`, a versão de referência é `set_lugares_patch_v2.md`; a versão sem sufixo está superada.
5. Preservar histórico de sessões e fatos já registrados. Não converter ausência de informação em acontecimento.
6. O estado atual deve respeitar a hierarquia de fontes definida nos documentos de campanha, em especial `logs/context_pack_atual.md` para NOW/L0.
7. O trabalho do assistente termina no guia. A integração técnica no repositório será executada pelo usuário.

## 1. Inventário de materiais

O diretório `plans/` contém **37 arquivos**. A classificação abaixo indica o tratamento proposto; os itens marcados como “revisar” não devem ser copiados automaticamente.

### 1.1 Patches incrementais — 8

| Material em `plans/` | Destino oficial | Operação | Observação |
|---|---|---|---|
| `arco_ativo_patch.md` | `board/arco_ativo.md` | Patch | Preservar regras gerais, camadas, protocolo off-screen e voz; aplicar somente os trechos indicados. |
| `board_campanha_patch.md` | `board/board_campanha.md` | Patch | Preservar histórico e seções não abrangidas pelo patch. |
| `consequencias_persistentes_patch.md` | `consequencias/consequencias_persistentes.md` | Patch | Não substituir o arquivo inteiro; preservar histórico. |
| `context_pack_atual_patch.md` | `logs/context_pack_atual.md` | Patch | Atualizar o snapshot sem apagar fatos permanentes e regras de continuidade. |
| `economia_braco_reaper_patch.md` | `economia.md` | Patch | Inserir P008 conforme instruções; não atribuir valor nem instalação. |
| `handoff_atual_patch.md` | `logs/handoff_atual.md` | Patch | Atualizar o handoff da sessão 036 para retomada na 037. |
| `registro_arquivos_patch.md` | `sistema/registro_arquivos.md` | Patch | Aplicar somente depois de fechar destinos e árvore final. |
| `set_lugares_patch_v2.md` | `sistema/set_lugares.md` | Patch | Usar V2 exclusivamente; ver ressalva de destilaria na seção 4. |

**Obsoleto:** `set_lugares_patch.md` não deve ser aplicado junto com V2. Manter apenas como histórico de staging ou removê-lo de `plans/` depois que o guia e a integração estiverem encerrados.

### 1.2 Substituições integrais — 16? Conferir classificação antes da execução

| Material em `plans/` | Destino oficial | Operação proposta |
|---|---|---|
| `plano_diretor.md` | `campanha/plano_diretor.md` | Substituição integral |
| `cronologia_campanha.md` | `campanha/cronologia_campanha.md` | Substituição integral |
| `arco_principal.md` | `campanha/arcos/arco_principal.md` | Substituição integral |
| `arcos_secundarios.md` | `campanha/arcos/arcos_secundarios.md` | Substituição integral |
| `arcos_encerrados.md` | `campanha/arcos/arcos_encerrados.md` | Substituição integral |
| `biotechnica_dossie.md` | `campanha/faccoes/biotechnica_dossie.md` | Substituição integral |
| `raffen_shiv.md` | `campanha/faccoes/raffen_shiv.md` | Substituição integral |
| `faccoes_geral.md` | `facoes/faccoes_geral.md` | Substituição integral |
| `faccao_relacionamentos.md` | `relacionamentos/faccao_relacionamentos.md` | Substituição integral |
| `reputacao.md` | `reputacao.md` | Substituição integral |
| `heat.md` | `heat.md` | Substituição integral |
| `event_queue.md` | `event_queue.md` | Substituição integral |
| `projetos_ryan.md` | `logs/projetos_ryan.md` | Substituição integral |
| `pulso_geral_pack_badlands.md` | `pulso_do_mundo/pack_badlands/pulso_geral.md` | Substituição integral |
| `recrutas_pack_badlands.md` | `pulso_do_mundo/pack_badlands/recrutas.md` | Substituição integral |
| `pack_badlands_faccao.md` | `facoes/pack_badlands.md` | Substituição integral |

> A contagem acima é **16 substituições integrais**, não 17. `badlands_node.md` é novo documento e está separado na seção 1.3. Antes da execução, comparar cada proposta integral com o arquivo oficial e confirmar que o material em `plans/` contém a versão completa, não apenas instruções ou excertos.

### 1.3 Novo documento — 1

| Material em `plans/` | Destino novo | Operação |
|---|---|---|
| `badlands_node.md` | `pulso_do_mundo/pack_badlands/badlands_node.md` | Criar novo documento |

O caminho ainda não existe na árvore oficial do ZIP. Não criar o arquivo antes de confirmar as referências cruzadas e o registro correspondente em `sistema/registro_arquivos.md`.

### 1.4 Planos de referência, concluídos, cancelados ou pendentes

| Material | Tratamento proposto |
|---|---|
| `README.md` | Índice administrativo de `plans/`; revisar depois para refletir o guia e o status real dos planos. Não é documento de estado da campanha. |
| `add-cyberpunk-red-mechanics.md` | Referência histórica de implementação; README informa ruleset v1.3.0 no plano e v1.4.0 como ruleset vivo. Não substituir regras atuais por este plano. |
| `add_cyberpunk_mecanichs.md` | Cancelado/superado; não integrar. |
| `auditoria_combates_canonicos.md` | Auditoria marcada como concluída; manter como referência, sem retcon. |
| `alex_specter_kane_vida_pessoal.md` | Folded; conteúdo indicado como consolidado em ficha/notas. Não copiar novamente. |
| `stitch_vida_pessoal_dinamica_crew.md` | Folded; não copiar novamente. |
| `echo_vida_pessoal_relacoes.md` | Folded; não copiar novamente. |
| `nia_brooks.md` | Folded; não copiar novamente. |
| `ryan_relacoes_veiculos_patrimonio.md` | Folded; não copiar novamente. |
| `Notas_extras_safehouse_e_dinamicas.md` | Folded; safehouse futura, não é SET NOW; não copiar novamente. |
| `Leopold_Habsbruck_consolidado.md` | Folded; não copiar novamente. |
| `add_reina_armor_energy_shield.md` | Folded; projeto continua não canônico; não converter em estado atual. |
| `olaria_integrada_pack.md` | Folded; conteúdo indicado como consolidado em `logs/projetos_ryan.md`; não copiar novamente. |
| `adds_reina.md` | Revisar destino e estado de integração; não copiar automaticamente. |
| `adds_lena_.md` | Revisar destino e estado de integração; não copiar automaticamente. |
| `agent_security.md` | Plano ativo; não confundir plano de implementação com estado narrativo já implementado. |
| `phase_2.md` | Pronto para implementação segundo o plano; depende de decisão/escopo e verificação de arquivos tocados. Não integrar automaticamente. |
| `CONTEXTO E DIRETRIZES — CONTINUID.md` | Brief não canônico; usar apenas como referência de preparação, não como fonte de estado. |
| `relatorio_auditoria_cyberpunk_red_linha_estavel.md` | Relatório de recomendações; avaliar recomendações individualmente, sem aplicar em bloco. |

**Nota de contagem:** somando 16 substituições integrais, 8 patches, 1 novo documento, 1 patch obsoleto e 19 planos de referência/pendentes, os 37 arquivos de `plans/` ficam classificados. Os itens marcados como “revisar” ainda exigem decisão de integração, não cópia automática.

---

## 2. Estado factual que a integração deve preservar

### 2.1 Sessão e continuidade

- Sessão 036 concluída; próxima sessão indicada é 037.
- Estado de referência: aproximadamente 11/08/2026, tarde, tenda do Pack Badlands.
- Ryan e Valkirya estão juntos na tenda; semana de despedida em andamento.
- A partida ao fim da semana é decisão de Ryan, sem cobrança externa.
- Conversas com Sasha e Lira já ocorreram; não repetir como pendências.
- Somente Ryan e Valk conhecem a conversa privada sobre a porta de Night City. Sasha e Lira não ouviram esse esclarecimento.
- A crew e a safehouse de Night City permanecem off-screen; Ryan ainda não ocupou a safehouse.
- E011 (visita à Doc Moreau) continua pendente para quando Ryan estiver em Night City e o NOW permitir.
- Não presumir que a sessão 037 já ocorreu.

### 2.2 Reaper e Cutter

- Reaper liderava a célula da Torre de Transmissão e foi morto por Ryan na operação de 04/07/2026.
- O braço recuperado na sessão 011 (17/07/2026) é de Reaper. Foi guardado na oficina; não foi instalado, modificado ou avaliado financeiramente.
- P008 deve registrar uma unidade, peça única, guardião A-RYA, localização Pack/Badlands/oficina e origem sessão 011.
- Cutter liderava outra célula. Reconhecimento em 04/08 observou sete pessoas; não houve entrada, combate, disparos ou raid. Debrief posterior concluiu sem raid.
- O destino posterior de Cutter não está confirmado. Não afirmar que está vivo, morto ou que a célula permanece intacta atualmente.

### 2.3 Pack Badlands e autonomia

- Mara, Elias e Tomas são membros estabelecidos, não recrutas em avaliação.
- Mara: estufa, hidroponia, água e ciclo biológico.
- Elias: refinaria, processamento e destilaria.
- Tomas: mecânica, manutenção e logística de suporte; não decide processos químicos ou biológicos.
- Instalações pertencem ao Pack. Operação cotidiana e decisões ordinárias não dependem de Ryan.
- A olaria de cinco câmaras foi concluída e testada na sessão 034; técnica transferida ao Pack.
- Destilaria pronta; primeiro ciclo sob responsabilidade de Elias. Não há confirmação, neste snapshot, de ciclo concluído ou lote produzido.
- Badlands Node v0.1 foi aprovado por Reyes na sessão 007 (03/07/2026), com piloto Água + Biodigestor. E007 permanece em andamento; não há evidência suficiente para declarar filtragem ou biodigestor concluídos/operacionais.
- Não inventar produção, colheitas, rendimentos, lotes, custos, instalações ou avanço retroativo.

---

## 3. Conflitos e correções já identificados

| ID | Material | Divergência | Tratamento no guia |
|---|---|---|---|
| C01 | `reputacao.md` | Mara aparece como “Recruta / Node” com “integração positiva”; Elias como “Recruta / Destilaria”; Tomas como “Recruta / Mecânica” com “monitoramento contínuo”. Isso contradiz o estado atual de membros estabelecidos. | Corrigir rótulos e descrições para funções atuais, preservando os valores de reputação se não houver delta documentado. |
| C02 | `faccao_relacionamentos.md` | Cabeçalho “Verificado até: sessão 033”, embora o conteúdo preparado incorpore estado posterior. | Atualizar para sessão 036 somente após conferir se todos os dados do arquivo realmente estão cobertos até essa sessão. |
| C03 | `pulso_geral_pack_badlands.md` / `recrutas_pack_badlands.md` | O nome `recrutas.md` é legado e pode induzir leitura errada. | Preservar o caminho por compatibilidade, mas explicitar no título/abertura que contém responsáveis operacionais estabelecidos. |
| C04 | `event_queue.md` / `badlands_node.md` | E007 está em andamento, mas não há confirmação de conclusão técnica do piloto. | Manter “em andamento”; referenciar `badlands_node.md`; não inferir percentual, instalação ou produção. |
| C05 | `set_lugares_patch_v2.md` | § da destilaria diz “em operação sob responsabilidade de Elias”, enquanto `recrutas_pack_badlands.md` e `pack_badlands_faccao.md` dizem destilaria pronta e primeiro ciclo sob responsabilidade de Elias, sem resultado confirmado. | Harmonizar para “instalação pronta; primeiro ciclo sob responsabilidade de Elias; início/conclusão e resultado não confirmados”. |
| C06 | `set_lugares_patch_v2.md` | Há uma frase inicial que diz “Olaria (E019): não está montada”, seguida por bloco que descreve olaria concluída e operacional. | Verificar contexto da frase: se for estado anterior ou instrução temporária, remover/substituir no patch final; não deixar contradição no documento definitivo. |
| C08 | Destinos de campanha | Os caminhos corretos dos dois dossiês são `campanha/faccoes/biotechnica_dossie.md` e `campanha/faccoes/raffen_shiv.md`, não diretamente `campanha/`. | Usar os destinos corrigidos na lista de substituições. |

### 3.1 Correção de uma classificação anterior

A primeira triagem verbal apontou equivocadamente `reputacao.md` como se não tivesse problema de status de recrutas. A leitura direta do arquivo preparado mostra que os três ainda aparecem com rótulos e descrições de integração/monitoramento. **C01 é, portanto, uma correção real e deve permanecer no guia.**

### 3.2 Ressalva sobre `set_lugares_patch_v2.md`

A V2 é a única versão a considerar, mas ainda precisa de harmonização interna antes de ser considerada pronta. Além da destilaria, a frase sobre a olaria não montada conflita com o bloco posterior que a declara concluída. O guia deve instruir a resolver ambas as contradições sem alterar fatos históricos.

---

## 4. Sequência recomendada de integração manual

A ordem abaixo é uma proposta de execução; não significa que o assistente fará as alterações.

1. **Fechar a auditoria dos materiais:** revisar os itens ainda pendentes da seção 1.4 e conferir os 16 documentos integrais contra seus destinos oficiais.
2. **Resolver os conflitos C01–C08:** registrar o texto final de cada correção antes de copiar ou substituir arquivos.
3. **Preparar as substituições integrais:** aplicar os 16 documentos aos destinos da seção 1.2, mantendo cópia dos originais.
4. **Criar `badlands_node.md`:** somente no destino indicado na seção 1.3.
5. **Aplicar patches incrementais:** seguir os próprios marcadores e instruções de cada patch; não substituir os arquivos inteiros.
6. **Auditar referências cruzadas:** conferir os pares listados na seção 5.
7. **Atualizar `sistema/registro_arquivos.md`:** só depois da árvore final estar definida, refletindo os caminhos realmente criados/substituídos.
8. **Revisar `plans/README.md`:** atualizar o índice e o status dos planos conforme o que de fato foi integrado; manter histórico de planos folded/cancelled.
9. **Auditoria final:** conferir links relativos, IDs, datas, status de eventos, duplicações e contradições. Remover materiais temporários de staging somente depois da integração local bem-sucedida e da conferência do usuário.

---

## 5. Referências cruzadas obrigatórias

| Origem | Conferir contra | Objetivo |
|---|---|---|
| `event_queue.md` | `logs/projetos_ryan.md` | E019 concluído; E020 apenas conceito; E007 em andamento. |
| `event_queue.md` | `pulso_do_mundo/pack_badlands/badlands_node.md` | E007 sem conclusão técnica presumida. |
| `pulso_do_mundo/pack_badlands/pulso_geral.md` | `pulso_do_mundo/pack_badlands/recrutas.md` | Responsabilidades e autonomia consistentes. |
| `pulso_do_mundo/pack_badlands/pulso_geral.md` | `facoes/pack_badlands.md` | Instalações, autonomia e histórico coerentes. |
| `sistema/set_lugares.md` | `pulso_geral.md` e `recrutas.md` | Estado da olaria, estufa, refinaria e destilaria consistente. |
| `economia.md` | `logs/downtime_ryan.md` | P008 não duplicado com P003; braço de Reaper não instalado nem avaliado. |
| `heat.md` | `reputacao.md` | Não confundir Heat com reputação; estados de facções coerentes. |
| `faccao_relacionamentos.md` | `facoes/raffen_shiv.md` e `event_queue.md` | Reaper e Cutter separados; E008 residual sem raid. |
| `board/arco_ativo.md` | `logs/context_pack_atual.md` | O NOW/L0 prevalece em divergências da cena atual. |
| `board/board_campanha.md` | `event_queue.md` e `consequencias_persistentes.md` | Board não contradiz eventos e consequências. |
| `logs/handoff_atual.md` | `logs/context_pack_atual.md` | Retomada da sessão 037 sem inventar avanço. |
| `sistema/registro_arquivos.md` | árvore final | Todos os caminhos existem e apontam para documentos corretos. |

---

## 6. Critérios de conclusão do guia

O guia só poderá ser marcado como **final** quando:

- [ ] Os 37 arquivos de `plans/` estiverem individualmente classificados.
- [ ] Os 16 destinos de substituição integral tiverem sido confirmados contra a árvore oficial.
- [ ] Os 8 patches tiverem instruções específicas conferidas com seus arquivos-base.
- [ ] O novo documento `badlands_node.md` tiver destino e referências confirmados.
- [ ] C01–C08 estiverem resolvidos ou explicitamente registrados como decisão pendente do usuário.
- [ ] As referências cruzadas da seção 5 estiverem verificadas.
- [ ] `registro_arquivos.md` refletir a árvore final planejada, sem declarar como existente algo que não será criado.
- [ ] O guia distinguir claramente o que é substituição, patch, novo arquivo e material apenas histórico/de referência.
- [ ] Não houver instrução para o assistente modificar o repositório; a execução técnica permanece com o usuário.

**Estado atual:** guia atualizado com inventário, estado factual, conflitos conhecidos e sequência preliminar. Ainda não é a versão final: faltam a revisão integral dos itens pendentes, a reconciliação de referências cruzadas e a validação completa dos destinos.
