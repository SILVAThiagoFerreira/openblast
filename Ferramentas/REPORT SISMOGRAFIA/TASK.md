# Tarefa Atual

## Contexto

O projeto já gera relatório sismográfico a partir de CSVs, mas precisava ser
reorganizado como sistema formal e disponibilizado online: configurável,
auditável, validado, compacto e documentado.

## Objetivo

Transformar o repositório em uma base estruturada para produção e evolução,
com separação clara de responsabilidades, rastreabilidade de execução,
artefatos nomeados de forma padronizada e uma versão web funcional no GitHub
Pages.

## Escopo

- estruturar documentação de sistema
- normalizar configuração externa
- separar leitura, validação, processamento e saída em módulos
- registrar logs de execução
- garantir nomes rastreáveis para os artefatos
- adicionar testes mínimos de validação
- publicar o gerador web no repositório Pages dedicado
- reduzir textos e consolidar o PDF/PNG em uma página A4 para até três pontos

## Fora De Escopo

- mudar a lógica técnica de conformidade da campanha
- alterar a interpretação dos CSVs de origem
- adicionar novas fontes de dados

## Ajustes Incorporados

- O PDF/PNG para até três pontos agora concentra resumo, gráficos e pontos em
  uma única página A4, mantendo a legibilidade dos gráficos.
- O layout de referência da campanha de 17/09/2026 foi incorporado: título
  “Resumo da Campanha Realizada”, escopo com a frase completa de fontes
  processadas, conclusão antes dos gráficos, cards sem régua vertical e
  status com ícone.
- O visual corporativo foi refinado para fundo branco: barras escuras
  repetitivas, sombras e selo circular foram removidos; cards agora usam
  contorno fino, regras editoriais, tipografia escura e badges semânticos
  claros, com a mesma composição no PDF, PNG e web.
- A proporção compartilhada dos dois gráficos usa `figure_height=4.8`, card
  de 174 pt e `CHART_TO_POINTS_GAP=16`; o Canvas web gera raster A4 de
  2481×3508 px.
- A ordem padrão dos pontos passou a ser a ordem estável dos arquivos de
  origem, mantendo a distância GPS como opção configurável.
- A nota WhatsApp preserva o texto operacional de referência, os qualificadores
  instrumentais e as quebras de linha Windows.
- O gerador web tem interface compacta, validação explícita, preservação de
  qualificadores `<` e `>` e downloads com o padrão `ENAEX_NSR-YYYYMMDD`.
- O gerador web oferece **Carregar exemplo**, usando três CSVs demonstrativos
  sanitizados configurados em `config.json`, sem publicar CSVs operacionais.
- A publicação usa `https://silvathiagoferreira.github.io/report-sismografia/`
  e a pasta `docs/` do repositório dedicado.

- Relatório PDF/PNG redesenhado para fundo branco sem caixas: título vermelho
  em maiúsculas, subtítulo cinza, rótulos de seção com fio fino, gráficos sem
  grade nem moldura, rótulos diretos nos pontos, legenda abaixo do gráfico,
  tabelas só com fios horizontais e rodapé com régua fina. A paleta foi
  atualizada em `config.json` (vermelho #B5121B, grafite #3D4148, cinza #8A8F96,
  guia rosa #E3B5B8). A versão web (`pages/`, `docs/`) ainda usa o visual anterior.

- Ultrapassagens da NBR 9653 passaram a aparecer explicitamente na nota
  WhatsApp (critério, valor medido e limite, com frequência para PPV), na
  conclusão do PDF/PNG (pontos acima da norma e dados ausentes) e no cartão do
  ponto (motivo ao lado do status, célula ultrapassada em vermelho). Antes, o
  status da nota dependia só do índice executivo (0,8 mm/s) e não avaliava a
  pressão acústica de 134 dB(L); um ponto acima da norma podia sair como
  “Todos os parâmetros estão em conformidade”. A regra está em `SPEC.md`
  (Regras De Negócio) e a estrutura em `DATA_SCHEMA.md` (2.1).
- Ponto com PPV medido mas sem frequência do eixo passou a ser dado ausente
  (`DADO AUSENTE`), e não conforme por omissão.
- Versão web: o painel inferior do PPV ficou mais alto (curva ABNT em ~32% da
  altura do gráfico, ticks em `vibration_y_tick_step`), a marca de quebra do eixo
  deixou de cobrir o tick de 1,0 e os rótulos dos pontos passaram a ficar em posição livre, cada um com uma
  seta fina para cada marcador do próprio ponto (três por comunidade no PPV), sem cobrir marcadores, linhas ou outros rótulos; os
  ticks do eixo Y ficam centralizados na linha.
- Versão web: os gráficos ganharam altura útil (canvas com proporção 1430×878 e
  cartão de 182 pt, com padding interno de 2 pt e "Pontos Monitorados" 12 pt abaixo).
  A versão Python mantém figure_height=4.8 e cartão de 174 pt; a divergência é
  intencional e vale só para o Pages. Coberto
  por `tests/test_charts_web.js`.

- Versão web: relatório revisado para leitura no celular (textos de 8 a 20 pt, gráficos com altura
  ajustada à página, numeração dos pontos nos gráficos quando há 4 ou mais pontos ou nomes longos, motivo do
  dado ausente, nota WhatsApp sem declarar conformidade quando falta dado). Substitui as medidas de cartão
  citadas acima. Pendente: sincronizar `pages/` com `docs/` na publicação e aplicar a mesma regra de dado
  ausente em `src/whatsapp.py`.

## Entregáveis

- arquivos de documentação completos
- `config.json` normalizado
- módulos em `src/` com responsabilidades separadas
- testes executáveis com `pytest`
- diretórios operacionais `input/`, `output/`, `logs/`, `tests/`
- versão web em `pages/` e cópia publicada em `docs/`

## Critérios De Aceite

- o projeto executa por um único ponto de entrada
- a configuração é externa
- as entradas são validadas antes do processamento
- os artefatos finais são nomeados de forma identificável
- os logs são gerados por execução
- há testes mínimos cobrindo carregamento, validação, processamento e saída
- o fluxo online gera PDF, PNG, TXT e ZIP sem enviar CSVs para servidor
- os arquivos de entrada e as saídas operacionais permanecem fora do commit
