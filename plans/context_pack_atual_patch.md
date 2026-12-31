# Patch incremental — `logs/context_pack_atual.md`

**Branch de referência:** `feature/linha-estavel`  
**Estado de referência:** sessão 036 concluída; próxima sessão 037; ~11/08/2026, tarde, tenda do Pack.  
**Tipo:** patch incremental. Não substituir o arquivo inteiro.

## Diagnóstico

[Certeza] O estado operacional do context pack está, no essencial, alinhado com o resumo da sessão 036 e com o handoff atual: tenda do Pack, residual íntimo alto, semana de despedida em andamento, conversas com Sasha/Lira feitas, porta de NC esclarecida, debrief concluído, olaria operacional e primeiro ciclo da destilaria sob Elias.

[Certeza] O canal reserva está corretamente descrito como existente, com Kaz e Sparrow, mas ainda não usado por Ryan. Steel permanece fora do canal e sem custo escrito. Não transformar isso em contato já realizado.

[Certeza] O destino de Cutter continua corretamente limitado ao último estado confirmado: reconhecimento e debrief feitos, sem raid. Não atualizar o destino de Cutter sem fonte posterior.

[Provável] O principal problema do arquivo não é o estado da cena, mas a sobreposição de instruções e o boot: o context pack manda ler “este pack + handoff”, enquanto o handoff determina também a leitura obrigatória de `fatos_duros.md`, `vozes.md` e `sessao_resumo_036.md`. A ordem detalhada do handoff deve prevalecer.

[Certeza] O context pack repete extensivamente o MOTOR e as regras de boca em mais de um lugar. A repetição aumenta o custo de manutenção e cria risco de divergência futura. Este patch não elimina os blocos canônicos; apenas esclarece a precedência do boot. Uma redução estrutural pode ser feita depois, em revisão própria, sem apagar regras.

## Alterações propostas

### 1. Ajustar a regra de boot no bloco MOTOR

**Localizar:** item `9. Chat novo` no bloco `## MOTOR`.

**Substituir por:**

```markdown
9. **Chat novo:** iniciar uma sessão nova, sem continuar threads longos degradados. Seguir a ordem de boot definida em [handoff_atual.md](handoff_atual.md): context pack, fatos duros, vozes (referência), handoff e resumo da sessão anterior. Este pack continua sendo a referência tier-0 para NOW, NORTE, AGENDA e estado operacional; não substitui as leituras obrigatórias do boot.
```

**Motivo:** elimina a ambiguidade sem contrariar a finalidade tier-0 do context pack.

### 2. Corrigir a indicação de precedência do NORTE

**Localizar:** a frase imediatamente abaixo de `## NORTE (orientação, não quest log)`:

```markdown
> Horizontes. **Não** é trilho. Se o pack divergir do `arco_ativo`, **vence este pack**.
```

**Substituir por:**

```markdown
> Horizontes. **Não** é trilho. Este pack é a fonte de verdade para o NOW e a cena L0. O `arco_ativo.md` organiza o arco L1 e o off-screen; divergências de estado imediato devem ser resolvidas a favor deste pack, sem descartar informações L1 que não contradigam o NOW.
```

**Motivo:** mantém a precedência já acordada para a cena atual, mas evita interpretar “vence este pack” como se o context pack anulasse todo o conteúdo L1 do board.

### 3. Tornar explícita a fronteira de conhecimento da porta de NC

**Localizar:** em `### Nó atual`, no parágrafo `**Estado.**`.

**Substituir apenas a frase:**

```markdown
Fato: 11/08 tarde, tenda. Residual alto. Conversas com Sasha/Lira feitas. Porta NC esclarecida (fechada do lado de Valk; contato de Ryan é dele).
```

**Por:**

```markdown
Fato: 11/08 tarde, tenda. Residual alto. Conversas com Sasha/Lira feitas. Entre Ryan e Valk, a porta de NC foi esclarecida: fechada do lado dela; o contato de Ryan com Sasha/Lira continua sendo decisão dele. Sasha e Lira não presenciaram nem conhecem o conteúdo dessa conversa privada.
```

**Motivo:** fixa no documento tier-0 a regra F10 que não pode se perder no boot. As conversas anteriores com Sasha e Lira não lhes dão conhecimento do esclarecimento privado posterior.

### 4. Ajustar a formulação da abertura da sessão 037

**Localizar:** em `### Cena de abertura sugerida (037)`, o parágrafo atual.

**Substituir por:**

```markdown
**Não continuar o chat da 036.**
11/08/2026, tarde, tenda do Pack. Residual íntimo alto. Semana de despedida em andamento. Conversas com Sasha/Lira já ocorreram. O esclarecimento da porta de NC foi privado entre Ryan e Valk; não atribuir esse conhecimento a Sasha ou Lira. Não reabrir jantar 023, SOP Condor, caixa 101, canyon ou base militar.
```

**Motivo:** torna a instrução de boot mais resistente a vazamento de conhecimento entre NPCs.

### 5. Manter as pendências atuais sem promover hipóteses

Não alterar os seguintes registros, pois estão coerentes com as fontes consultadas:

- `Canal reserva`: existe; Ryan, Kaz e Sparrow; ainda não usado por Ryan; mensagem fica no servidor; não é rádio ao vivo.
- `Steel`: sem contato e sem custo escrito.
- `Crew / safehouse`: off-screen em Night City; Ryan ainda não ocupou a casa; chegada não equivale a reunião.
- `Cutter / E008`: reconhecimento e debrief concluídos; sem raid; destino posterior não confirmado.
- `E019`: olaria de cinco câmaras concluída e técnica de peças transferida ao Pack.
- `Destilaria`: primeiro ciclo sob Elias; Ryan não precisa permanecer.
- `Semana de despedida`: em andamento; conversas com Sasha/Lira feitas.

## Itens que não devem ser alterados neste patch

1. Não mover o NOW para Night City nem abrir a planta da casa antes de Ryan chegar e o NOW ser atualizado.
2. Não transformar o canal reserva em mensagem enviada, resposta recebida ou contato já estabelecido.
3. Não criar atividade off-screen nova para Steel, Kaz, Sparrow ou a crew.
4. Não declarar Cutter morto ou vivo; o destino posterior permanece não confirmado.
5. Não converter a semana de despedida em obrigação de cenas formais ou em cobrança pela partida.
6. Não reabrir o jantar 023, SOP Condor, caixa 101, canyon ou base militar.
7. Não remover as regras do MOTOR, META-ROTEIRO ou Boca. A redundância é uma questão de manutenção, não autorização para apagar regras neste patch.

## Verificações de integração

- [ ] Aplicar as quatro substituições acima no `logs/context_pack_atual.md`.
- [ ] Conferir que `logs/handoff_atual.md` mantém a ordem de boot: context pack → fatos duros → vozes → handoff → resumo 036.
- [ ] Conferir a fronteira F10: apenas Ryan e Valk conhecem o conteúdo do esclarecimento privado da porta NC.
- [ ] Conferir `board/arco_ativo.md` com o patch preparado anteriormente; o arquivo atual no branch ainda contém estado antigo (sessão 034 / 10/08) e não deve ser tratado como mais recente que os planos revisados.
- [ ] Conferir `event_queue.md`: E015 e E019 resolvidos; E008 sem raid; E011 pendente para quando Ryan estiver em NC.
- [ ] Conferir `logs/projetos_ryan.md`: olaria concluída; destilaria sob Elias; E020 continua apenas conceito.
- [ ] Conferir `sistema/set_lugares.md`: cartão da oficina deve indicar a olaria montada e operacional.
- [ ] Atualizar `guia_integracao_repo.md` com este patch e suas dependências.

## Arquivos correlatos

| Arquivo | Ação na integração |
| --- | --- |
| `logs/handoff_atual.md` | Manter; conferir boot e snapshot contra o context pack atualizado. |
| `board/arco_ativo.md` | Aplicar o patch já preparado; o original consultado ainda está desatualizado. |
| `event_queue.md` | Conferir E008, E011, E015 e E019 contra o estado do pack. |
| `logs/sessao_resumo_036.md` | Fonte de validação da última sessão; não precisa ser reescrito. |
| `sistema/fatos_duros.md` | Leitura obrigatória no boot; não alterar sem evidência de mudança de fato estável. |
| `sistema/vozes.md` | Referência de voz; não é fonte do estado da cena. |
| `sistema/set_lugares.md` | Corrigir o cartão da oficina para refletir a olaria operacional. |
| `guia_integracao_repo.md` | Acrescentar este patch à sequência de integração. |

---

**Resultado da revisão:** o context pack pode continuar servindo como tier-0 após estas correções. Não há evidência nas fontes consultadas para alterar NOW, data in-game, estado relacional ou pendências quentes. A limpeza de duplicações deve ser tratada separadamente para não introduzir regressão nas regras de narração.
