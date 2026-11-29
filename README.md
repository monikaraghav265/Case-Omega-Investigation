# Case Omega: Investigating a Ransomware Attack on a Healthcare Network

Digital forensic investigation report and supporting files for the assignment
*Case Omega - Investigating a Ransomware Attack on a Healthcare Network*.

- **Name:** Monika Raghav
- **Roll No.:** 2301420010

> The organisation, hosts, IP addresses and malware family in this project are **fictional**.
> All log files are **synthetic** and were created for this academic exercise.

## Contents

| Path | Description |
|---|---|
| `report/Case_Omega_Investigation_Report.pdf` | Final investigation report |
| `evidence/` | Synthetic e-mail gateway, Windows Security, Sysmon and firewall logs, sample ransom note |
| `timeline/attack_timeline.csv` | 24-event correlated timeline with MITRE ATT&CK mapping |
| `iocs/iocs.csv` | Indicators of compromise |
| `figures/attack_kill_chain.png` | Kill-chain diagram |
| `scripts/verify_hashes.py`, `SHA256SUMS.txt` | Evidence integrity verification |

## Verify evidence integrity

```bash
python scripts/verify_hashes.py
```

Every line should print `OK`.

## Case summary

A phishing e-mail with a macro-enabled attachment (18 Nov 2026) led to credential theft,
lateral movement, exfiltration of 38.2 GB of data, backup destruction and finally ransomware
encryption on 22 Nov 2026. See the report for evidence analysis, timeline, impact assessment,
recovery strategy and prevention recommendations.
