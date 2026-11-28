from datetime import datetime
from pathlib import Path

def save_report(target, scan_name, scan_output, status):

    # Locate project root
    project_dir = Path(__file__).resolve().parent.parent

    # Create reports directory
    report_dir = project_dir / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)

    # Generate timestamp
    timestamp = datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%s"
        )

    filename = f"netsentinel_{timestamp}.txt"

    report_path = report_dir / filename
      # Prepare report
    report_content = f"""
=======================================================
                 NETSENTINEL v1.0
             Network Reconnaissance Report
=======================================================

Target          : {target}
Scan Type       : {scan_name}
Date and Time   : {timestamp}
Scan Status     : {status}

------------------- SCAN RESULTS ----------------------

{scan_output}

=======================================================
             End of NetSentinel Report
=======================================================
"""

    try:
        with report_path.open("w", encoding="utf-8") as file:
            file.write(report_content)

        return report_path

    except OSError as error:

        print(f"[!] Report saving failed : {error}")

        return None

