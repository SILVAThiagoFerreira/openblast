Você está dentro do projeto `sismo_onepage_codex`.

Objetivo: manter e melhorar um gerador local de relatório onepage de monitoramento sismográfico, usando apenas CSVs exportados de sismógrafos.

Requisitos funcionais:

1. Ler todos os arquivos `.CSV` em `data/input/` ou no caminho passado por `--input`.
2. Identificar automaticamente os pontos monitorados a partir de `TitleString1`, `Title::Location` ou nome do arquivo.
3. Extrair:
   - Data e hora do evento.
   - Cliente/empresa.
   - Número de série e calibração.
   - Distância GPS.
   - Distância escalonada e carga quando existirem no campo `ScaledDistance`.
   - PSPL e frequência do microfone.
   - PVS.
   - PPV transversal, vertical e longitudinal.
   - Frequência transversal, vertical e longitudinal.
   - Resultado de teste do geofone e microfone.
4. Avaliar conformidade:
   - Pressão sonora contra `limits.sound_pressure_db` em `config.json`.
   - Vibração contra a curva `limits.nbr9653_curve` em `config.json`.
   - Status executivo de vibração contra `limits.vibration_status_mm_s`.
5. Gerar uma pasta datada de saída em `outputs/` com:
   - PDF onepage.
   - PNG do relatório.
   - Nota rápida para WhatsApp.
   - JSON com todos os dados extraídos e avaliações.
   - Gráficos em PNG.
   - Cópia dos CSVs originais para rastreabilidade.
6. Manter o layout clean corporativo, fundo branco, cores Enaex, seções verdes e cartões com sombra leve.
7. Substituir gráficos comuns pelos gráficos da ABNT NBR 9653:
   - Pressão sonora x distância com limite de 134 dB.
   - PPV x frequência com curva de limite da NBR.
   - O gráfico de vibração deve começar em 0 no eixo X e em 0 no eixo Y, sem escala logarítmica.

Restrições:

- Não depender de internet para rodar.
- Não quebrar compatibilidade com Windows.
- Manter `config.json` como fonte de limites e identidade visual.
- Preservar `dados_extraidos.json` com dados auditáveis.
- Evitar alterar o nome dos arquivos finais sem necessidade.

Tarefa sugerida para manutenção:

1. Rode `python main.py --input examples/input --config config.json --out outputs`.
2. Valide se PDF, PNG, nota WhatsApp e JSON foram criados.
3. Caso altere layout ou extração, rode novamente com os exemplos.
