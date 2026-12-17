# Redacted sample alert

This example summarizes a lab event from a supplied TheHive alert. The source IP has been replaced with the documentation-only address `192.0.2.10`.

| Field | Redacted example value |
|---|---|
| Wazuh rule | `2502` |
| Wazuh level | `10` |
| Description | User missed the password more than one time |
| Agent | `cible-srvr` |
| Source IP | `192.0.2.10` (redacted) |
| MITRE technique | `T1110` — Brute Force |
| MITRE tactic | Credential Access |
| Random Forest prediction | `benign` |
| Attack probability | `27.94%` |
| ML mode | Advisory only |
| MISP result | `ip-src`, Network activity |
| MISP event | SOC Lab - Kali SSH Attack Simulation (event 1) |
| Cortex analyzer | `VirusTotal_GetReport_3_1` |
| Cortex status in capture | `Waiting` |

The prediction is not a statement that the activity was harmless. It is one advisory model output and must be interpreted alongside Wazuh evidence and analyst investigation. The sample Cortex status was Waiting; no completed report is claimed.
