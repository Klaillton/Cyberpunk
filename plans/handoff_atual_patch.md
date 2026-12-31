# Patch incremental — `logs/handoff_atual.md`

Branch: `feature/linha-estavel`

## 1. Estado atual (snapshot)

Na tabela `Estado atual (snapshot)`, acrescentar uma linha:

| Braço de Reaper | Scavenged por Ryan na sessão 011 (17/07); guardado na oficina do Pack para modificações futuras. Sem modificação concluída registrada. | Consultar `economia.md` — novo item P008. |

Na linha `Cutter`, substituir:

`Corte 04/08 **feito**. Debrief **feito**. Vigilância se precisar. Sem raid.`

por:

`Corte 04/08 **feito**. Debrief **feito**. Sem raid. Não há vigilância contínua confirmada; destino posterior de Cutter não confirmado.`

## 2. Prompt de abertura — bloco Estado

Acrescentar ao bloco de estado, junto das informações sobre a oficina/Pack:

`- Braço de Reaper scavenged por Ryan na sessão 011 (17/07), guardado na oficina do Pack para modificações futuras; ainda sem modificação registrada. Ver P008 em economia.md.`

## 3. Validação de consistência

- Não confundir Reaper com Cutter: Reaper morreu na operação da Torre; o braço recuperado é dele.
- Cutter liderava outra célula Raffen. O reconhecimento/debrief de 04/08 não confirma morte, captura ou destino posterior.
- O braço não é dinheiro, não é eddie e não deve ser somado ao lote genérico P003 de componentes eletrônicos.
- Não inventar estado de conservação, peças funcionais, valor de mercado, compatibilidade ou modificação já realizada.
- O item fica registrado no estoque persistente; a menção no handoff é apenas um apontamento para esse registro.

## 4. Arquivos relacionados

- `economia.md`: criar P008 para o braço recuperado.
- `logs/sessao_resumo_011.md` / `logs/chats/sessao_011.md`: fonte histórica para validar origem e recuperação.
- `sistema/registro_arquivos.md`: já aponta `economia.md` como SoT de estoque; não exige mudança estrutural.
