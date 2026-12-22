from __future__ import annotations

from typing import Dict, List

from .compliance import format_exceedance
from .measurements import format_record_value


def fmt_num(value, digits=3):
    if value is None:
        return "N/D"
    return f"{float(value):.{digits}f}".replace('.', ',')


def fmt_date(value: str | None) -> str:
    if not value:
        return "N/D"
    parts = str(value).split('-')
    if len(parts) == 3:
        return f"{parts[2]}/{parts[1]}/{parts[0]}"
    return str(value)


def _fmt_limit(value) -> str:
    if value is None:
        return "N/D"
    return str(value).replace(".", ",")


def build_whatsapp_note(records: List[Dict], summary: Dict, config: Dict) -> str:
    vib_limit = config.get("limits", {}).get("vibration_status_mm_s", 0.8)
    event_date = fmt_date(summary.get("event_date"))
    client = summary.get("client") or config.get("project", {}).get("client_default") or "N/D"
    base_normativa = config.get("project", {}).get("base_normativa", "NBR 9653:2018")

    over_limit_points = [
        record.get("point_name") or "N/D"
        for record in records
        if record.get("evaluation", {}).get("vibration_status_ok") is False
    ]
    below_limit = summary.get("all_below_configured_vibration_limit")

    # Índice executivo: informativo, separado da conformidade normativa.
    if below_limit is False:
        vibration_status = f"⚠️ Índices de vibração: acima de {_fmt_limit(vib_limit)} mm/s. Pontos: {', '.join(over_limit_points) if over_limit_points else 'N/D'}."
    elif below_limit is True:
        vibration_status = f"✅ Índices de vibração: abaixo de {_fmt_limit(vib_limit)} mm/s."
    else:
        vibration_status = "⚠️ Índices de vibração: dados insuficientes para avaliação."

    # Status normativo: derivado dos critérios da NBR 9653, nunca do índice executivo.
    all_conforme = summary.get("all_conforme_abnt")
    exceedance_points = summary.get("nbr_exceedance_points", [])
    missing_points = summary.get("missing_evaluation_points", [])
    status_lines: List[str] = []
    if all_conforme is False:
        status_lines.append(f"⚠️ *STATUS:* Verificar pontos acima dos limites da *{base_normativa}*:")
        for entry in exceedance_points:
            details = "; ".join(format_exceedance(item) for item in entry.get("exceedances", []))
            status_lines.append(f"   • {entry.get('point_name') or 'N/D'}: {details}")
        if missing_points:
            status_lines.append(f"   • Dado ausente para avaliação: {', '.join(missing_points)}")
    elif all_conforme is True and not missing_points:
        status_lines.append(f"✅ *STATUS:* Todos os parâmetros estão em conformidade com a *{base_normativa}*.")
    else:
        status_lines.append(f"⚠️ *STATUS:* Verificar dados ausentes para a *{base_normativa}*.")
        if missing_points:
            status_lines.append(f"   • Dado ausente para avaliação: {', '.join(missing_points)}")

    point_lines: List[str] = []
    for record in records:
        point_lines.extend(
            [
                f" *{record.get('point_name') or 'N/D'}*",
                f"   • PVS: {format_record_value(record, 'pvs_mm_s', 3)} mm/s",
                f"   • PSPL: {format_record_value(record, 'pspl_db', 1)} dB(L)",
                (
                    "   • PPV: "
                    f"Tran {format_record_value(record, 'tran_ppv_mm_s', 3)} | "
                    f"Vert {format_record_value(record, 'vert_ppv_mm_s', 3)} | "
                    f"Long {format_record_value(record, 'long_ppv_mm_s', 3)} mm/s"
                ),
                "",
            ]
        )
    if point_lines:
        point_lines.pop()

    lines = [
        "*MONITORAMENTO SISMOGRÁFICO - ENAEX*",
        "---",
        f" *Cliente:* {client}",
        f" *Data:* {event_date}",
        "",
        "Prezados,",
        "Seguem os níveis de vibração e pressão acústica registrados no evento. Os detalhes técnicos completos podem ser consultados no relatório (imagem) em anexo.",
        vibration_status,
        "",
        *point_lines,
        "",
        "---",
        *status_lines,
        "",
        "_Consulte a imagem anexa para mais detalhes._",
        "",
        "Atenciosamente,",
        "*Enaex*",
    ]
    return "\n".join(lines)
