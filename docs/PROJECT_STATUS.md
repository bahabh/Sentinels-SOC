# Project status

## Demonstrated / implemented
- VirtualBox lab with Production, Attack/Test and Management networks.
- OPNsense virtual firewall/router.
- Wazuh Agent on the target and central Wazuh monitoring.
- SSH authentication alerts, including Wazuh rules 5760, 5503 and 2502 in recorded tests.
- Apache access-log monitoring and HTTP 404 detection (rule 31101, level 5).
- OPNsense filterlog event observed by Wazuh (rule 100112, level 3).
- Main n8n alert workflow logic with LLM, ML, MISP and Cortex branches.
- TheHive alert containing Wazuh, AI, ML and unified-enrichment sections.
- MISP event example for the lab indicator.
- Cortex VirusTotal analyzer selected in the workflow (captured sample status: Waiting).
- Separate n8n workflow for the Dashy live-alert panel.
- Dashy dashboard and local Ollama / Open WebUI setup.
- FastAPI ML API and one sample prediction included in a TheHive alert.

## Incomplete / not verified
- Successful SMTP email delivery.
- Telegram notifications, Tailscale and MTTD/MTTR measurements.
- A completed Cortex result for the supplied sample event.
- Final train/test evaluation metrics for the Wazuh-oriented Random Forest.
- Fully implemented Response Center or automated response actions.
- Exact deployed versions of Wazuh, MISP, Cortex and n8n.
- Comprehensive OPNsense log coverage; one filterlog event was observed.

The workflow examples in this repository are sanitized and intentionally inactive. They are examples for review and reconfiguration, not turnkey deployments.
