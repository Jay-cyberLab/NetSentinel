
from datetime import datetime
from pathlib import Path


def save_report(original_target, resolved_ip, scan_name, scan_output, status):
    project_dir = Path(__file__).resolve().parent.parent
    report_dir = project_dir / "reports"

    report_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    filename = f"netsentinel_{timestamp}.txt"
    report_path = report_dir / filename

    report_content = f"""
========================================
           NETSENTINEL REPORT
========================================

Original Target : {original_target}
Resolved IP     : {resolved_ip}
Scan Type       : {scan_name}
Timestamp       : {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Status          : {status}

========================================
              SCAN RESULTS
========================================

{scan_output}

========================================
             END OF REPORT
========================================
"""

    try:
        with report_path.open("w", encoding="utf-8") as file:
            file.write(report_content)

        return report_path

    except OSError as error:
        print(f"[!] Report saving failed: {error}")
        return None
