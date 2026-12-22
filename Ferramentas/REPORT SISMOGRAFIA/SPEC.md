# Especificação Técnica

## Objetivo Funcional

Processar uma campanha sismográfica a partir de CSVs de sismógrafo, avaliar conformidade técnica, gerar relatório executivo, produzir nota de WhatsApp e registrar os artefatos de execução.

## Regras De Negócio

- Cada execução representa uma campanha.
- Os registros de uma execução devem compartilhar a mesma `event_date`.
- A leitura baseia-se nos CSVs processados pelo parser do projeto.
- O resumo executivo usa os dados consolidados dos registros válidos.
- A conformidade de vibração usa a curva configurada em `limits.nbr9653_curve`,
  aplicada à frequência de cada eixo (Tran, Vert, Long) do próprio registro.
- A conformidade de pressão acústica usa `limits.sound_pressure_db`
  (134 dB(L) pico, equivalente a 100 Pa, item 5.2 da NBR 9653:2018).
- A conformidade geral com a ABNT NBR 9653:2018 é a combinação dos dois
  critérios acima: qualquer critério falho torna o ponto “VERIFICAR”; critério
  sem dado torna o ponto “DADO AUSENTE”. PPV presente sem a frequência do
  eixo, ou PSPL ausente, é dado ausente e nunca conformidade implícita.
- Todo ponto que ultrapassa um critério normativo deve aparecer
  explicitamente, com critério, valor medido e limite (e frequência, para PPV),
  em três lugares: nota WhatsApp, conclusão do PDF/PNG e cartão do ponto. O
  status geral da nota e da conclusão é derivado da norma, nunca do índice
  executivo.
- O limite executivo de vibração usa `limits.vibration_status_mm_s`. Ele é um
  índice operacional da campanha e não define conformidade com a NBR 9653.
- O site permite alterar o target executivo de vibração por execução, com valor inicial de `0,8 mm/s`.
- O site permite ocultar a linha “Índices de vibração” do relatório sem remover a avaliação dos dados.
- O texto de WhatsApp deve usar apenas formatação compatível com WhatsApp.
- Qualificadores instrumentais `<` e `>` devem ser preservados nos registros e
  exibidos nas saídas, sem serem convertidos silenciosamente em igualdade.
- Os pontos são apresentados na ordem estável dos arquivos de origem quando
  `processing.record_order` está em `source_order` (padrão). A ordenação por
  distância GPS continua disponível quando configurada explicitamente como
  `gps_distance_ascending`.

## Validações Obrigatórias

- A configuração deve existir e ter as seções mínimas definidas.
- Os campos obrigatórios do registro devem existir antes do processamento.
- Valores numéricos precisam ser finitos e não negativos quando aplicável.
- Datas devem seguir `YYYY-MM-DD`.
- Um lote com múltiplas datas de evento é rejeitado por padrão.
- O resumo processado precisa ser coerente com a quantidade de registros.
- Os artefatos finais precisam existir e ter tamanho maior que zero.
- O PDF precisa ser legível, abrir corretamente e conter os títulos dos dois
  gráficos normativos na primeira página.
- O PNG precisa ser um raster A4 válido e legível.

## Tratamento De Erros

- Erros de configuração geram `ConfigurationError`.
- Erros de validação geram `ValidationError`.
- Erros de geração de artefato geram `OutputError`.
- O `main.py` captura erros do domínio do projeto e encerra com código diferente de zero.
- Erros inesperados também encerram a execução com falha explícita.

## Decisões Técnicas

- JSON foi mantido como formato de configuração por já existir no repositório.
- O diretório padrão de saída é `output/`.
- O diretório de logs é `logs/`.
- Os nomes dos arquivos finais usam o prefixo `ENAEX_NSR` e a data do evento.
- O nome da pasta de execução é derivado de data e hora para rastreabilidade.
- O gráfico de vibração usa eixo Y quebrado quando a faixa dos pontos é muito pequena em relação à curva normativa.
  Na versão web, o painel da curva ABNT ocupa cerca de 32% da altura do gráfico e o painel do PPV recebe o restante,
  com ticks no passo `vibration_y_tick_step`. Com até três pontos de nome curto (até 26 caracteres), cada rótulo
  tem uma seta fina para cada marcador do próprio ponto (três por comunidade no PPV). Com quatro pontos ou mais,
  ou com nome longo, os gráficos usam o número do ponto, o mesmo que antecede o nome em “Pontos Monitorados”;
  no PPV o número fica no maior eixo e pontos coincidentes dividem o rótulo.
- O PNG do relatório é gerado por rasterização direta da primeira página do PDF, preservando a proporção original.
- Para até três pontos, os dois gráficos normativos ficam lado a lado na mesma
  página A4 do resumo. Campanhas maiores usam páginas de continuação apenas
  para os pontos excedentes.
- A composição da primeira página reserva folga fixa para o rodapé, impedindo que cartões e tabelas finais avancem sobre a assinatura visual.
- A primeira página segue a ordem: cabeçalho, “Resumo da Campanha Realizada” (quatro indicadores), “Conclusão
  Técnica”, os dois gráficos e até três blocos de pontos. Ponto com dado ausente impede declarar conformidade
  total no PDF e na nota WhatsApp.

## Identidade Visual do Relatório

Contrato da versão web (`pages/js/`), que é a emissão em uso. `src/report.py` mantém o layout Python próprio.

- **Linguagem:** fundo branco, sem cartões, molduras, sombras ou preenchimentos; blocos separados por fios finos.
- **Cores:** vermelho `#B5121B` no título e na semântica de ultrapassagem; grafite `#3D4148`; cinzas; conformidade
  em texto pequeno `#3F7600`.
- **Cabeçalho e rodapé:** título, `CAMPANHA dd/mm/aaaa - CLIENTE` e logo Enaex uma única vez; rodapé
  `BASE NORMATIVA: ... - DNA - ENAEX` com o ícone de DNA.
- **Tamanhos (pt):** título 20; indicadores 20; conclusão e nome do ponto 11; tabelas 9; rótulos mínimos 8
  (inclusive dentro dos gráficos, fora o que for reduzido para caber numa célula).
- **Pontos:** três colunas na largura total, rótulo à esquerda e valor à direita; status em texto; o motivo
  informa o critério ultrapassado ou o dado ausente.
- **Aproveitamento da página:** os gráficos ficam lado a lado, com altura de 210 a 370 pt conforme a sobra, e o
  raster é gerado na mesma proporção; a sobra restante vai para linhas e espaços dos blocos.

## Limitações Conhecidas

- O parser depende do layout dos CSVs compatíveis com a exportação atual.
- O sistema foi calibrado para a campanha e a estrutura de dados observadas neste projeto.
- Se os campos obrigatórios mudarem na origem, a validação deve ser atualizada.

## Critérios De Sucesso

- relatório, PNG, nota, JSON, manifesto e gráficos são gerados corretamente
- os nomes dos arquivos seguem o padrão configurado
- a execução deixa rastro em log e manifesto
- a validação ocorre antes do processamento
- o sistema permanece modular e extensível

## Contrato da versão online

- A aplicação é estática e roda no navegador; não há upload para servidor.
- A entrada é um ou mais `.IDFW.CSV` da mesma campanha.
- O botão **Carregar exemplo** busca somente os três fixtures demonstrativos
  configurados em `config.json`/`pages/js/config.js`; eles têm o mesmo schema do
  cabeçalho IDFW, mas não representam uma fonte operacional.
- A validação ocorre antes da avaliação de conformidade e rejeita campos
  essenciais ausentes, números inválidos e datas de evento misturadas.
- Os downloads mantêm o prefixo `ENAEX_NSR` e a data consolidada do evento.
