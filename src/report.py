def build_report(before, after, log, outlier_info=None):
    lines = []
    lines.append("DATA QUALITY AUDIT REPORT")
    lines.append("")
    lines.append("Quality score (before -> after)")
    for key in ["completeness", "uniqueness", "validity", "score"]:
        lines.append(f"- {key}: {before[key]} -> {after[key]}")
    lines.append("")
    lines.append("Cleaning log")
    for e in log.entries:
        lines.append(f"- {e['step']}: {e['detail']} ({e['reason']})")
    if outlier_info:
        lines.append("")
        lines.append("Outlier information (flagged, not removed)")
        lines.append(f"- {outlier_info}")
    return "\n".join(lines)