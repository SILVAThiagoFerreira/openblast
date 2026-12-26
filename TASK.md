# TASK

## Contexto
O repositorio possui um hub visual OpenBlast para ferramentas da operação US Vale Verde. A base precisa ser organizada como um sistema de dados auditavel, reutilizavel e compreensivel por terceiros.

## Objetivo
Transformar a planilha de entrada em manifestos validados para dois hubs, com configuracao externa, logs por execucao, saidas reproduziveis, copy revisada e testes minimos.

## Escopo
- Criar arquitetura modular em `src/`.
- Criar configuracao externa em `config.json`.
- Criar documentacao tecnica e operacional.
- Criar validacao de dados antes do processamento.
- Criar saida consumida pelo front-end.
- Criar agrupamento de ferramentas por hub no manifesto e no front-end com copy objetiva.
- Criar publicacao do hub US Vale Verde e publicacao publica filtrada.
- Permitir exclusoes pontuais por publicacao via configuracao, sem mexer na planilha de origem.
- Retirar `correcao-de-cargas` dos dois hubs publicados por exclusao configurada, preservando a linha de origem e os metadados para auditoria.
- Manter as ferramentas locais `plano-de-fogo-previsto` e `ANALIZADOR DE FUROS - OPITDEV` somente no hub US Vale Verde.
- Manter a ferramenta local `Criador de Aviso de Desmonte` somente no hub US Vale Verde.
- Manter a ferramenta local `Criador de Report de Planejamento de Sismografia` somente no hub US Vale Verde.
- Manter a ferramenta local `Carteira de Habilitação Interna - CHI - Enaex Brasil` somente no hub US Vale Verde.
- Criar testes automatizados minimos.
- Manter `correcao-de-cargas`, `analisador-de-sismograma` e `analise-de-desvios-de-inclinacao-e-azimute` no hub `Ferramentas Gerais`.
- Retirar `openblast-nbr9653` da planilha de origem, dos metadados e dos manifestos publicados após a remoção da ferramenta da pasta de ferramentas.
- Manter a ferramenta de análise de desvios separada do dashboard operacional de inclinação, azimute e profundidade publicado no Hub de Dashboards.

## Fora de escopo
- Reescrever o visual do hub fora do padrão OpenBlast; refinamentos de hierarquia, busca, filtro e responsividade permanecem no escopo quando preservam o padrão visual.
- Trocar a planilha por outro formato de origem.
- Implementar banco de dados ou backend persistente.

## Entregaveis
- Documentacao completa.
- `config.json`.
- `main.py`.
- Modulos em `src/`.
- Testes em `tests/`.
- Manifesto US Vale Verde em `output/usvaleverde/`.
- Manifesto publico em `output/public/`.
- Logs em `logs/`.

## Criterios de aceite
- Todos os arquivos obrigatorios existem e nao estao vazios.
- A planilha e lida e validada antes do processamento.
- O manifesto gerado alimenta o front-end.
- A execucao gera log e resumo identificaveis.
- Os testes passam.
- Cards podem ser ocultados de uma homepage especifica por configuracao, sem remover a ferramenta da origem.
- O card `Análise de Cargas - OpitAPP` nao aparece nos manifestos `public` e `usvaleverde`, embora a origem continue validada com 15 registros após o cadastro da ferramenta CHI.
- Publicar `Relatório de Profundidades - OPITDEV` no hub US Vale Verde a partir da linha validada da planilha, mantendo o processamento DXF local no navegador.

## Grupos por assunto (2026-12-26)

Esta secao substitui as mencoes anteriores a `Ferramentas Gerais`, `Ferramentas Locais` e `Ferramentas US Vale Verde`, e aos nomes antigos das ferramentas.

- Grupos: `Perfuração`, `Plano de Fogo e Desmonte`, `Sismografia` e `Pessoas`.
- O hub publico publica somente as ferramentas listadas em `included_repository_ids` do target `public`. Ferramenta nova fica fora do publico ate ser incluida ali.
- Cada ferramenta exige `summary` (linha curta do card) em `tool_metadata`.
