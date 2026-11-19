# Pipeline De Execução

## 1. Carregamento Da Configuração

- Entrada: `config.json`
- Saída: configuração normalizada em memória
- Validação: presença das seções mínimas e tipos esperados

## 2. Inicialização De Logs

- Entrada: configuração validada
- Saída: arquivo de log em `logs/`
- Validação: o arquivo deve ser criado e receber mensagens da execução

## 3. Leitura Das Entradas

- Entrada: pasta ou arquivo CSV definido em `paths.input_dir` ou `--input`
- Saída: lista de registros estruturados
- Validação: os CSVs precisam existir, ser parseáveis e manter os
  qualificadores instrumentais quando presentes

## 4. Validação Das Entradas

- Entrada: registros lidos
- Saída: registros aprovados para processamento
- Validação: campos obrigatórios, datas, numerais e coerência do lote

## 5. Processamento

- Entrada: registros validados
- Saída: registros avaliados e resumo da campanha
- Validação: consistência entre o número de registros e o resumo
- Conformidade: PSPL contra 134 dB(L) e PPV de cada eixo contra a curva NBR 9653 na frequência do próprio eixo. Cada ultrapassagem fica em `nbr_exceedances` e cada dado ausente em `missing_criteria`; o índice executivo não define conformidade.

## 6. Validação Dos Resultados

- Entrada: resumo e registros processados
- Saída: confirmação de que o resultado pode ser persistido
- Validação: data do evento, quantidade de pontos e coerência mínima

## 7. Geração Das Saídas

- Entrada: resultados processados e configuração
- Saída: PDF, PNG, nota WhatsApp, JSON consolidado, manifesto e gráficos. A nota e a conclusão listam cada ponto com critério ultrapassado (critério, valor e limite); o cartão de cada ponto mostra o motivo e destaca em vermelho a célula ultrapassada.
  Para até três pontos, PDF e PNG são uma página A4 com resumo, os dois
  gráficos lado a lado em cards de 174 pt, os cartões dos pontos e o rodapé;
  acima disso, o PDF recebe páginas de continuação.
- Validação: todos os arquivos devem existir, ter tamanho maior que zero,
  abrir corretamente e manter a composição visual em escopo textual, cartões
  horizontais por ponto, cabeçalho leve, badges semânticos claros, gráficos
  lado a lado e rodapé sem sobreposição.

## 8. Geração De Logs

- Entrada: mensagens da execução
- Saída: log final em `logs/`
- Validação: o log deve conter início, progresso e encerramento da execução

## 9. Encerramento

- Entrada: manifesto final
- Saída: retorno de sucesso ou erro explícito
- Validação: código de saída zero em sucesso, diferente de zero em falha

## 10. Pipeline web no navegador

- A página aceita um ou mais `.IDFW.CSV` por seleção ou arraste.
- `pages/js/parser.js` lê os arquivos localmente e `validation.js` rejeita
  registros incompletos antes da conformidade.
- `pages/js/report.js` e `pages/js/charts.js` geram o mesmo contrato visual e
  de nomes da versão Python; a proporção do Canvas é derivada de
  `charts.figure_width`/`figure_height` e resulta em 1430×763 px para a
  configuração de referência.
- A opção **Carregar exemplo** busca os três fixtures estáticos de
  `pages/assets/examples/`, coloca-os na mesma lista de arquivos escolhidos e
  só então usa o pipeline normal de leitura, validação e geração.
- A ordenação online usa `processing.record_order=source_order`, compatível
  com o pipeline Python e com os nomes estáveis dos arquivos.
- Os downloads do navegador são PDF, PNG, TXT e ZIP; nenhum CSV sai do
  dispositivo.

## 11. Publicação do GitHub Pages

- `pages/` é a fonte de trabalho do checkout Python.
- O repositório dedicado `SILVAThiagoFerreira/report-sismografia` publica
  `main:/docs` em
  `https://silvathiagoferreira.github.io/report-sismografia/`.
- Antes do push, a cópia de `pages/` deve ser sincronizada com `docs/` e a
  publicação deve ser verificada no navegador.
