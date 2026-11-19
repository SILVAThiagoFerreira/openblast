from __future__ import annotations

from copy import deepcopy
from pathlib import Path

from src import compliance
from src.compliance import campaign_summary, evaluate_records, format_exceedance
from src.config_loader import load_config


CONFIG = load_config(Path("config.json"))


def _record(**overrides):
    base = {
        "source_file": "a.IDFW.CSV",
        "point_name": "PONTO A",
        "event_date": "2026-09-17",
        "pspl_db": 105.0,
        "pvs_mm_s": 0.2,
        "tran_ppv_mm_s": 0.3,
        "tran_freq_hz": 30.0,
        "vert_ppv_mm_s": 0.3,
        "vert_freq_hz": 30.0,
        "long_ppv_mm_s": 0.3,
        "long_freq_hz": 30.0,
        "numeric_qualifiers": {},
    }
    base.update(overrides)
    return base


def test_curve_limit_is_interpolated_by_axis_frequency():
    curve = CONFIG["limits"]["nbr9653_curve"]
    assert compliance.interpolate_limit(10, curve) == 17.727272727272727
    assert compliance.interpolate_limit(50, curve) == 50


def test_ppv_above_curve_is_listed_as_exceedance_and_fails_the_point():
    record = _record(long_ppv_mm_s=25.0, long_freq_hz=10.0)
    [evaluated] = evaluate_records([record], CONFIG)
    evaluation = evaluated["evaluation"]

    assert evaluation["overall_conforme_abnt"] is False
    assert evaluation["nbr_vibration_ok"] is False
    assert evaluation["nbr_exceedances"] == [
        {
            "criterion": "ppv_nbr9653",
            "axis": "Long",
            "value": 25.0,
            "limit": compliance.interpolate_limit(10.0, CONFIG["limits"]["nbr9653_curve"]),
            "freq_hz": 10.0,
        }
    ]


def test_pressure_above_134_db_is_an_exceedance_even_when_vibration_is_low():
    record = _record(pspl_db=138.0)
    [evaluated] = evaluate_records([record], CONFIG)
    evaluation = evaluated["evaluation"]

    assert evaluation["sound_ok"] is False
    assert evaluation["overall_conforme_abnt"] is False
    assert evaluation["nbr_exceedances"] == [
        {"criterion": "pspl", "axis": None, "value": 138.0, "limit": 134.0, "freq_hz": None}
    ]


def test_ppv_without_axis_frequency_is_missing_data_not_conformity():
    record = _record(long_freq_hz=None)
    [evaluated] = evaluate_records([record], CONFIG)
    evaluation = evaluated["evaluation"]

    assert evaluation["nbr_vibration_ok"] is None
    assert evaluation["overall_conforme_abnt"] is None
    assert "long_ppv_mm_s:freq_hz" in evaluation["missing_criteria"]


def test_executive_target_does_not_define_normative_conformity():
    config = deepcopy(CONFIG)
    config["limits"]["vibration_status_mm_s"] = 60.0
    record = _record(long_ppv_mm_s=25.0, long_freq_hz=10.0)
    [evaluated] = evaluate_records([record], config)

    assert evaluated["evaluation"]["vibration_status_ok"] is True
    assert evaluated["evaluation"]["overall_conforme_abnt"] is False


def test_campaign_summary_lists_points_with_exceedances_and_missing_data():
    records = evaluate_records(
        [
            _record(point_name="OK"),
            _record(point_name="PSPL", pspl_db=138.0),
            _record(point_name="FREQ", long_freq_hz=None),
        ],
        CONFIG,
    )
    summary = campaign_summary(records, CONFIG)

    assert summary["all_conforme_abnt"] is False
    assert [entry["point_name"] for entry in summary["nbr_exceedance_points"]] == ["PSPL"]
    assert summary["missing_evaluation_points"] == ["FREQ"]


def test_format_exceedance_uses_comma_decimals_and_units():
    assert format_exceedance(
        {"criterion": "ppv_nbr9653", "axis": "Long", "value": 25.0, "limit": 17.727, "freq_hz": 10.0}
    ) == "Long 25,000 mm/s > 17,73 mm/s a 10,0 Hz"
    assert format_exceedance(
        {"criterion": "pspl", "axis": None, "value": 138.0, "limit": 134.0, "freq_hz": None}
    ) == "PSPL 138,0 dB(L) > 134,0 dB(L)"
