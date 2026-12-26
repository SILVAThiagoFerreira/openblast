from __future__ import annotations

from src.config_loader import load_config
from src.data_reader import read_workbook
from src.processor import build_manifest, build_tool_records, make_timestamp
from src.validator import validate_inputs


def test_processor_builds_manifest(temp_workspace):
    config = load_config(temp_workspace["config_path"])
    workbook = read_workbook(
        temp_workspace["input_workbook"],
        config["workbook"]["sheet_name"],
        config["workbook"]["header_row"],
    )
    report = validate_inputs(config, workbook)
    assert report.is_valid

    records = build_tool_records(config, workbook)
    generated_at = make_timestamp(config)
    manifest = build_manifest(
        config,
        workbook,
        records,
        "20260525_120000",
        generated_at,
        publication_target=config["resolved_primary_publication_target"],
    )

    assert len(records) == 15
    assert manifest["source"]["row_count"] == 15
    assert manifest["counts"]["valid_rows"] == 14
    assert manifest["publication"]["published_tool_count"] == 14
    assert manifest["counts"]["hub_count"] == 4
    assert manifest["publication"]["slug"] == "usvaleverde"
    assert "tool_count" not in manifest["hubs"][0]
    assert "tool_count" not in manifest["hubs"][1]
    assert [hub["title"] for hub in manifest["hubs"]] == [
        "Perfuração",
        "Plano de Fogo e Desmonte",
        "Sismografia",
        "Pessoas",
    ]
    assert [tool["formal_title"] for tool in manifest["hubs"][0]["tools"]] == [
        "Perfil de Furo",
        "Desvios de Inclinação e Azimute",
        "Consolidação Plan./Exec.",
        "Analisador de Furos - OPITDEV",
        "Relatório de Profundidades - OPITDEV",
    ]
    assert [tool["formal_title"] for tool in manifest["hubs"][1]["tools"]] == [
        "Delimitações - DXF e KMZ",
        "Plano de Fogo Previsto",
        "Plano de Fogo Realizado",
        "Aviso de Desmonte",
        "Tempos e Movimentos",
    ]
    assert [tool["formal_title"] for tool in manifest["hubs"][2]["tools"]] == [
        "Planejamento de Sismografia",
        "Monitoramento Sismográfico",
        "Analisador de Sismograma - Waveform",
    ]
    assert [tool["formal_title"] for tool in manifest["hubs"][3]["tools"]] == [
        "CHI - Habilitação Interna",
    ]
    assert [tool["formal_title"] for tool in manifest["tools"]] == [
        "Delimitações - DXF e KMZ",
        "Consolidação Plan./Exec.",
        "Tempos e Movimentos",
        "Perfil de Furo",
        "Plano de Fogo Realizado",
        "Monitoramento Sismográfico",
        "Analisador de Sismograma - Waveform",
        "Desvios de Inclinação e Azimute",
        "Plano de Fogo Previsto",
        "Analisador de Furos - OPITDEV",
        "Aviso de Desmonte",
        "Planejamento de Sismografia",
        "Relatório de Profundidades - OPITDEV",
        "CHI - Habilitação Interna",
    ]
    assert all(tool["repository_id"] != "correcao-de-cargas" for tool in manifest["tools"])
    assert manifest["tools"][1]["description"] == (
        "Algoritmo para consolidação operacional de dados de perfuração planejada e executada."
    )
    assert manifest["tools"][2]["description"] == (
        "Sistema de acompanhamento de frota em operações de carregamento de explosivo para análise de tempos e movimentos."
    )
    assert manifest["tools"][2]["status"] == "Em desenvolvimento"
    assert manifest["tools"][2]["status_indicator"] is False
    assert manifest["tools"][1]["status"] == "Online"
    assert manifest["tools"][1]["status_indicator"] is True
    assert manifest["tools"][7]["description"] == (
        "Ferramenta web para importar DXF de execução de furos, analisar desvios de inclinação, azimute e profundidade e exportar relatórios em PDF e Excel."
    )
    assert manifest["tools"][9]["description"] == (
        "Analisador local de furos a partir de DXF do O-PitDev, com seleção entre pré-corte e face, tratativas por furo e exportação de lâmina operacional em PNG/PDF."
    )
    assert manifest["tools"][10]["description"] == (
        "Criação de avisos de desmonte com áreas de influência, estruturas próximas, croqui operacional e exportação em PDF."
    )


def test_processor_builds_public_manifest(temp_workspace):
    config = load_config(temp_workspace["config_path"])
    workbook = read_workbook(
        temp_workspace["input_workbook"],
        config["workbook"]["sheet_name"],
        config["workbook"]["header_row"],
    )
    records = build_tool_records(config, workbook)
    generated_at = make_timestamp(config)
    public_target = config["resolved_publication_targets"][0]
    manifest = build_manifest(
        config,
        workbook,
        records,
        "20260525_120000",
        generated_at,
        publication_target=public_target,
    )

    assert manifest["publication"]["slug"] == "public"
    assert manifest["source"]["row_count"] == 15
    assert manifest["counts"]["valid_rows"] == 5
    assert manifest["publication"]["published_tool_count"] == 5
    assert manifest["counts"]["hub_count"] == 3
    assert "tool_count" not in manifest["hubs"][0]
    assert [hub["title"] for hub in manifest["hubs"]] == ["Perfuração", "Plano de Fogo e Desmonte", "Sismografia"]
    assert [tool["formal_title"] for tool in manifest["tools"]] == [
        "Delimitações - DXF e KMZ",
        "Perfil de Furo",
        "Monitoramento Sismográfico",
        "Analisador de Sismograma - Waveform",
        "Desvios de Inclinação e Azimute",
    ]
    assert all(tool["repository_id"] != "correcao-de-cargas" for tool in manifest["tools"])
