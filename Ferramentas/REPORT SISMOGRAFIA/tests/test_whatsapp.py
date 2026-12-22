from __future__ import annotations

from src.whatsapp import build_whatsapp_note


def test_whatsapp_note_keeps_reference_operational_layout_and_ppv_details():
    config = {
        "project": {
            "client_default": "US MINERAÇÃO VALE-VERDE",
            "base_normativa": "ABNT NBR 9653:2018",
        },
        "limits": {"vibration_status_mm_s": 0.8},
    }
    record = {
        "point_name": "BARRAGEM DE REJEITOS",
        "event_date": "2026-09-17",
        "pvs_mm_s": 0.110,
        "pspl_db": 102.9,
        "tran_ppv_mm_s": 0.127,
        "vert_ppv_mm_s": 0.127,
        "long_ppv_mm_s": 0.127,
        "numeric_qualifiers": {
            "tran_ppv_mm_s": "<",
            "vert_ppv_mm_s": "<",
            "long_ppv_mm_s": "<",
        },
        "evaluation": {"vibration_status_ok": True},
    }
    summary = {
        "event_date": "2026-09-17",
        "client": "US MINERAÇÃO VALE-VERDE",
        "all_below_configured_vibration_limit": True,
    }

    note = build_whatsapp_note([record], summary, config)

    assert "*MONITORAMENTO SISMOGRÁFICO - ENAEX*" in note
    assert "Prezados," in note
    assert "• PPV: Tran <0,127 | Vert <0,127 | Long <0,127 mm/s" in note
    assert "_Consulte a imagem anexa para mais detalhes._" in note


def _exceeded_summary(**overrides):
    summary = {
        "event_date": "2026-09-17",
        "client": "US MINERAÇÃO VALE-VERDE",
        "all_below_configured_vibration_limit": True,
        "all_conforme_abnt": False,
        "nbr_exceedance_points": [
            {
                "point_name": "COMUNIDADE DE TORROES",
                "exceedances": [
                    {"criterion": "pspl", "axis": None, "value": 138.0, "limit": 134.0, "freq_hz": None}
                ],
            }
        ],
        "missing_evaluation_points": [],
    }
    summary.update(overrides)
    return summary


def test_whatsapp_reports_pressure_exceedance_even_when_executive_target_is_met():
    config = {
        "project": {"client_default": "US MINERAÇÃO VALE-VERDE", "base_normativa": "ABNT NBR 9653:2018"},
        "limits": {"vibration_status_mm_s": 0.8},
    }
    record = {
        "point_name": "COMUNIDADE DE TORROES",
        "pvs_mm_s": 0.4,
        "pspl_db": 138.0,
        "tran_ppv_mm_s": 0.3,
        "vert_ppv_mm_s": 0.3,
        "long_ppv_mm_s": 0.3,
        "evaluation": {"vibration_status_ok": True, "overall_conforme_abnt": False},
    }

    note = build_whatsapp_note([record], _exceeded_summary(), config)

    assert "✅ Índices de vibração: abaixo de 0,8 mm/s." in note
    assert "⚠️ *STATUS:* Verificar pontos acima dos limites da *ABNT NBR 9653:2018*:" in note
    assert "   • COMUNIDADE DE TORROES: PSPL 138,0 dB(L) > 134,0 dB(L)" in note
    assert "Todos os parâmetros estão em conformidade" not in note


def test_whatsapp_status_is_conforme_only_when_normative_criteria_pass():
    config = {
        "project": {"client_default": "US MINERAÇÃO VALE-VERDE", "base_normativa": "ABNT NBR 9653:2018"},
        "limits": {"vibration_status_mm_s": 0.8},
    }
    summary = _exceeded_summary(all_conforme_abnt=True, nbr_exceedance_points=[])
    record = {"point_name": "PONTO", "evaluation": {"vibration_status_ok": True, "overall_conforme_abnt": True}}

    note = build_whatsapp_note([record], summary, config)

    assert "✅ *STATUS:* Todos os parâmetros estão em conformidade com a *ABNT NBR 9653:2018*." in note


def test_missing_data_never_reports_full_conformity():
    from src.whatsapp import build_whatsapp_note

    summary = {
        "all_conforme_abnt": True,
        "missing_evaluation_points": ["PONTO SEM FREQUENCIA"],
    }
    note = build_whatsapp_note([], summary, {})

    assert "Todos os parâmetros estão em conformidade" not in note
    assert "Dado ausente para avaliação: PONTO SEM FREQUENCIA" in note
