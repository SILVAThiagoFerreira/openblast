# OpenBlast

## Propósito
Este projeto transforma a planilha `input/repositorios_github_pages.xlsx` em manifestos validados que alimentam dois hubs visuais da OpenBlast US MVV: o hub US Vale Verde completo e o hub público filtrado, sem os botões de alternância entre hubs.

## Problema que resolve
Os hubs visuais precisam de uma fonte de dados confiavel, auditavel e reproduzivel. A planilha guarda os identificadores e URLs das ferramentas, mas o front-end precisa de um formato normalizado, validado e agrupado por hub. Este projeto faz essa ponte.

## Visão geral da arquitetura
- `input/`: planilha de origem com os repositorios.
- `config.json`: parametros externos, regras de validacao, metadados visuais e agrupamento dos hubs.
- `main.py`: unico ponto de entrada.
- `src/`: leitura, validacao, processamento, logs e saida.
- `output/`: manifestos consumidos pelo front-end e resumo de execucao.
- `logs/`: registros timestampados de cada execucao.
- `index.html`: redirecionamento para `usvaleverde/`.
- `public/index.html`: hub público filtrado.
- `usvaleverde/index.html`: hub US Vale Verde completo.
- `script.js`, `styles.css`: interface estatica compartilhada pelos dois hubs.
- `VISUAL_STANDARD.md`: contrato do padrao visual OpenBlast para futuras alteracoes de interface.

## Fluxo de uso
1. Ajuste a planilha de entrada se necessario.
2. Ajuste `config.json` para novos parametros ou novos repositorios.
3. Execute `python main.py`.
4. Publique os arquivos gerados em `output/` junto com o front-end.

## Entradas esperadas
- `input/repositorios_github_pages.xlsx`
- `config.json`

## Saidas geradas
- `output/usvaleverde/tools_manifest.json`
- `output/public/tools_manifest.json`
- `output/run_summary_<run_id>.json`
- `index.html`
- `public/index.html`
- `usvaleverde/index.html`
- `logs/pipeline_<run_id>.log`

## Como configurar
- `paths`: caminhos de entrada, saida e logs.
- `artifacts`: nomes dos arquivos gerados.
- `validation`: regras de aceite da planilha e dos URLs.
- `tool_metadata`: descricao, tipo de icone e cores de cada ferramenta.
- `hubs`: agrupamento, ordenacao e copy dos hubs exibidos no front-end.
- `publishing.targets`: define quais grupos entram no hub US Vale Verde e quais entram no hub público.
- `publishing.targets[].excluded_repository_ids`: remove cards específicos de uma publicação sem alterar a planilha; use quando a ferramenta continua existindo na origem, mas nao deve aparecer em uma homepage publica.
- `correcao-de-cargas` continua registrada na planilha e nos metadados para manter a rastreabilidade da origem, mas está excluída dos dois targets publicados (`public` e `usvaleverde`).
- As ferramentas `correcao-de-cargas` e `analisador-de-sismograma` são classificadas no grupo `Ferramentas Gerais`; a primeira permanece fora dos dois targets publicados por exclusão configurada.
- A ferramenta `analise-de-desvios-de-inclinacao-e-azimute` pertence ao hub `Ferramentas Gerais`, aparece nos dois hubs de ferramentas e deve ser descrita como ferramenta de importação DXF e exportação de relatórios, não como dashboard.
- As ferramentas `usmvv_planned_and_executed_data_consolidation`, `temposemovimentos` e `pfr-openblast` pertencem ao hub `Ferramentas US Vale Verde`.
- A ferramenta `plano-de-fogo-previsto` pertence ao grupo `Ferramentas Locais` e é publicada em `https://silvathiagoferreira.github.io/plano-de-fogo-previsto/`.
- A ferramenta `ANALIZADOR DE FUROS - OPITDEV` pertence ao grupo `Ferramentas Locais` e é publicada no endereço estável `https://silvathiagoferreira.github.io/analizador-de-pre-corte-opitdev/`.
- A ferramenta `Criador de Aviso de Desmonte` pertence ao grupo `Ferramentas Locais` e é publicada em `https://silvathiagoferreira.github.io/aviso-desmonte/`.
- A ferramenta `Criador de Report de Planejamento de Sismografia` pertence ao grupo `Ferramentas Locais` e usa o Pages `https://silvathiagoferreira.github.io/planejador-campanha-sismografia/`.

## Como executar
```bash
python main.py
```

## GitHub Pages
Depois de publicar o repositório, os dois hubs ficam no mesmo projeto:
- Raiz do projeto: `https://silvathiagoferreira.github.io/openblast/` redireciona para `usvaleverde/`
- Hub US Vale Verde: `https://silvathiagoferreira.github.io/openblast/usvaleverde/`
- Hub de Ferramentas Abertas: `https://silvathiagoferreira.github.io/openblast/public/`

O arquivo `.nojekyll` na raiz evita processamento do Jekyll e mantém os caminhos estáticos servidos como foram gerados.

## Como validar resultados
- `python -m pytest`
- conferir `output/usvaleverde/tools_manifest.json`
- conferir `output/run_summary_<run_id>.json`
- conferir `logs/pipeline_<run_id>.log`

## Padrao visual
Mudancas de interface devem seguir `VISUAL_STANDARD.md`. Esse arquivo descreve o padrao OpenBlast de luxo discreto, tons de branco, geometria mais quadrada, presenca minima do logo e regras para futuras IAs ou desenvolvedores.

## Como evoluir o projeto
- Adicione novas ferramentas na planilha, em `tool_metadata` e no hub correspondente em `hubs.groups`; em seguida, execute o pipeline para regerar os manifestos e os snapshots das páginas iniciais.
- Se a ferramenta puder ser compartilhada, mantenha-a em `Ferramentas Gerais`; se for interna, mantenha-a em `Ferramentas US Vale Verde`.
- A ferramenta `openblast-nbr9653` foi retirada do cadastro da planilha e dos dois hubs; o card `ABNT NBR 9653*` nao faz mais parte das publicacoes.
- As ferramentas `correcao-de-cargas`, `analisador-de-sismograma` e `analise-de-desvios-de-inclinacao-e-azimute` permanecem mapeadas para `Ferramentas Gerais`.
- Se uma ferramenta precisar sair de apenas uma publicacao, prefira `publishing.targets[].excluded_repository_ids` em vez de remover a linha da planilha.
- Para retirar uma ferramenta dos dois hubs publicados sem apagar sua origem, registre o ID em `excluded_repository_ids` nos dois targets e mantenha a validação da planilha intacta.
- Títulos exibidos vêm da planilha; descrições e metadados visuais vêm de `config.json`.
- A homepage oferece busca textual, filtro por grupo e contagem dinâmica sem alterar o contrato dos manifestos.
- Nao altere o contrato do manifesto sem atualizar `script.js`, `DATA_SCHEMA.md` e os testes.
- Toda mudanca de regra deve ser documentada em `SPEC.md`.

## Decisoes tecnicas fixadas
- A planilha e a fonte de verdade para IDs e URLs.
- Metadados visuais e status vivem no config porque nao existem na planilha; por padrão, os cards exibem `Online` com indicador.
- O front-end consome `output/usvaleverde/tools_manifest.json` para o hub US Vale Verde e `output/public/tools_manifest.json` para o hub publico.
- O front-end renderiza os grupos `Ferramentas Gerais` e `Ferramentas US Vale Verde` no hub US Vale Verde e somente `Ferramentas Gerais` no hub publico.
- Erros de validacao interrompem a geracao do manifesto.
- `validation.require_tool_metadata` e um guardrail e deve permanecer `true`.
- A ferramenta `Relatório de Profundidades - OPITDEV` pertence ao grupo `Ferramentas Locais` e é publicada em `https://silvathiagoferreira.github.io/relatorio-profundidades-opitdev/`.
- A ferramenta `Carteira de Habilitação Interna - CHI - Enaex Brasil` pertence ao grupo `Ferramentas Locais` e é publicada em `https://silvathiagoferreira.github.io/chi-usvaleverde/`; por conter dados de habilitação interna, não entra no hub público.

## Grupos por assunto (2026-12-26)

Esta secao substitui as mencoes anteriores a `Ferramentas Gerais`, `Ferramentas Locais` e `Ferramentas US Vale Verde`, e aos nomes antigos das ferramentas.

- Grupos: `Perfuração`, `Plano de Fogo e Desmonte`, `Sismografia` e `Pessoas`.
- O hub publico publica somente as ferramentas listadas em `included_repository_ids` do target `public`. Ferramenta nova fica fora do publico ate ser incluida ali.
- Cada ferramenta exige `summary` (linha curta do card) em `tool_metadata`.
