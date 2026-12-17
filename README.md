# Sentinels SOC

<p align="center">
  <img src="docs/architecture.svg" alt="Sentinels SOC architecture" width="100%">
</p>

<h1 align="center">Sentinels SOC</h1>
<p align="center"><strong>An AI-assisted Security Operations Center built in a virtualized laboratory.</strong></p>
<p align="center">Security Monitoring · Incident Management · Threat Intelligence · Workflow Automation · ML-assisted Triage</p>

<p align="center">
  <img alt="Project status" src="https://img.shields.io/badge/status-laboratory%20prototype-blueviolet">
  <img alt="SIEM" src="https://img.shields.io/badge/SIEM-Wazuh-00AEEF">
  <img alt="Automation" src="https://img.shields.io/badge/automation-n8n-EA4B71">
  <img alt="Python" src="https://img.shields.io/badge/Python-FastAPI%20%7C%20scikit--learn-3776AB">
  <img alt="LLM" src="https://img.shields.io/badge/LLM-Ollama%20%7C%20Llama%203.1-8B5CF6">
</p>

## Overview

**Sentinels SOC** is an educational SOC laboratory that connects endpoint monitoring, alert handling, threat-intelligence enrichment, workflow automation, machine-learning assistance, local LLM analysis, and a central dashboard.

Wazuh collects and detects events. n8n orchestrates alert processing. A local Llama 3.1 model creates an analyst-oriented explanation. A Random Forest API provides an additional advisory prediction. MISP and Cortex support indicator enrichment. TheHive stores the alert context, while Dashy provides a central entry point and displays recent TheHive alerts.

> **Scope:** This is a laboratory prototype, not a production-ready SOC. ML output is advisory only. Analyst review is required before response decisions.

## Why this project?

Security teams use specialized platforms for monitoring, investigation, intelligence, and automation. Sentinels SOC explores how these tools can exchange context so an analyst can follow a more coherent workflow:

- centralize access to SOC services;
- collect endpoint and service logs;
- forward selected Wazuh alerts into incident management;
- attach AI-generated explanations and an ML prediction;
- enrich observable data through MISP and Cortex;
- display recent incidents in one dashboard.

## Project screenshots

### Sentinels SOC dashboard

The dashboard brings together monitoring, automation, threat intelligence, the local AI assistant, and live alert visibility in one interface.

<p align="center">
  <img src="docs/images/soc-dashboard.webp" alt="Sentinels SOC dashboard showing service panels and live alerts" width="100%">
</p>

### Virtual lab architecture

The lab is organized into production, attack/test, and management networks, with OPNsense routing between them and Ollama running locally on the host machine.

<p align="center">
  <img src="docs/images/lab-architecture.webp" alt="VirtualBox Sentinels SOC lab architecture" width="100%">
</p>

## Architecture

The VirtualBox laboratory uses three logical networks:

| Network | Subnet | Role |
|---|---|---|
| Production | `192.0.2.0/24` | Monitored Linux target |
| Attack / test | `198.51.100.0/24` | Controlled test source (Kali) |
| Management | `203.0.113.0/24` | Wazuh and SOAR infrastructure |

| Machine | Lab address | Main components |
|---|---:|---|
| Kali Linux | `198.51.100.10` | Controlled test activity |
| Target (`cible-srvr`) | `192.0.2.10` | Linux, Apache, Postfix, Wazuh Agent |
| Wazuh VM (`wazuhsrvr`) | `203.0.113.10` | Wazuh Manager, Indexer, Dashboard, FastAPI ML API, Random Forest model |
| SOAR VM (`soarsrvr`) | `203.0.113.11` | Docker stack: n8n, TheHive, MISP, Cortex, Redis and Dashy; separate Python live-alert display |
| Windows host | Host machine | VirtualBox, Ollama, Llama 3.1 8B and Open WebUI |

OPNsense routes and filters traffic between the lab networks. Wazuh also received OPNsense `filterlog` events in the lab (example rule `100112`). This is evidence of observed firewall events, not proof that every firewall event is comprehensively monitored.

See [the architecture diagram](docs/architecture.svg).

## Main alert workflow

![Main workflow](docs/workflow.svg)

### n8n workflow implementation

The screenshot below shows the implemented n8n workflow, including the LLM analysis, ML assessment, MISP/Cortex enrichment, merge, TheHive submission, and email notification nodes.

<p align="center">
  <img src="docs/images/n8n-alert-workflow.webp" alt="n8n workflow for Wazuh alert analysis, enrichment and TheHive submission" width="100%">
</p>

1. The Wazuh Agent forwards endpoint events to the Wazuh Manager for analysis.
2. A selected Wazuh alert enters n8n through the `Wazuh-Alert` POST webhook.
3. n8n extracts fields such as rule ID, level, description, full log, agent, timestamp, source IP and MITRE metadata.
4. The workflow processes three branches:
   - **LLM analysis:** Ollama / Llama 3.1 8B produces “What happened”, “How serious it looks”, and “What the analyst should check first”.
   - **ML assessment:** n8n sends the Wazuh `all_fields` object to the FastAPI `/predict-alert` endpoint on the Wazuh VM. The Random Forest result is advisory only.
   - **Enrichment:** n8n searches MISP using the extracted source IP and submits an IP observable to the configured Cortex analyzer `VirusTotal_GetReport_3_1`.
5. n8n combines the original alert, AI analysis, ML assessment and enrichment details, then submits an alert to TheHive.
6. An email-notification node is configured in the workflow export. Successful email delivery has not been confirmed by the available test evidence.

### Live dashboard alert flow

A separate workflow, **Dashy - TheHive Live Alerts**, exposes the `soc-dashboard/alerts` GET webhook. It queries TheHive for the ten newest alerts, sorts them by creation time, formats selected fields, and returns the results. The Python live-alert display service retrieves that response and Dashy embeds the display in its Live SOC Alerts panel.

## Technology stack

| Technology | Role |
|---|---|
| VirtualBox | Virtualized laboratory |
| OPNsense | Virtual firewall/router |
| Kali Linux | Controlled test machine |
| Ubuntu/Linux | Target and infrastructure VMs |
| Wazuh | Endpoint monitoring, log collection and rule-based alerts |
| n8n | Webhooks and workflow orchestration |
| TheHive | Alert and incident management |
| MISP | Threat-intelligence events and indicator search |
| Cortex | Observable analysis |
| Docker | SOAR application deployment |
| Redis | Supporting service |
| Python / FastAPI | ML prediction API |
| scikit-learn / Random Forest | Advisory alert-classification baseline |
| Ollama / Llama 3.1 8B | Local language-model analysis |
| Open WebUI | Browser interface for local LLM |
| Dashy | Central SOC dashboard |

## Demonstrated evidence

The following examples are supported by the lab evidence collected during development:

| Activity | Wazuh rule | Level | Observed result |
|---|---:|---:|---|
| Repeated SSH authentication failure | `2502` | 10 | Forwarded to TheHive with MITRE `T1110` |
| SSH authentication failure | `5760` | 5 | Failed SSH login from Kali |
| PAM login failure | `5503` | 5 | Authentication failure on `cible-srvr` |
| Apache access log with HTTP 404 | `31101` | 5 | Three requests to nonexistent test paths generated alerts |
| OPNsense allowed-traffic log | `100112` | 3 | `filterlog` event received by Wazuh Manager |

One supplied TheHive alert showed:
- Wazuh rule `2502`, level `10`, agent `cible-srvr`;
- MITRE technique `T1110` and tactic `Credential Access`;
- Random Forest prediction `benign`, attack probability `27.94%`, explicitly **advisory only**;
- MISP indicator `198.51.100.10`, type `ip-src`, event **SOC Lab - Kali SSH Attack Simulation** (event ID `1`);
- Cortex analyzer `VirusTotal_GetReport_3_1`, with status `Waiting` in that captured example.

The addresses shown above use documentation-only ranges in this public example. Replace them with your own private addresses when building a lab.

## Machine-learning notes and limitations

The Wazuh VM ML service runs in Python **3.14.4**. The direct package versions recorded from the working environment are in [requirements.txt](machine-learning/ml-service/requirements.txt).

The Wazuh-oriented Random Forest baseline uses six structured features:

- `rule_level`
- `full_log_present`
- `full_log_length`
- `data_present`
- `data_key_count`
- `predecoder_present`

The workflow sends the Wazuh `all_fields` object to `/predict-alert`; the service extracts those features. The available evidence confirms an example prediction was attached to a TheHive alert. It does **not** include final train/test sizes, a confusion matrix, precision, recall or F1-score for this Wazuh-oriented model.

Separate CIC-IDS2017 experiments produced strong metrics on one split but poor generalization to some attack families. Those metrics are not the performance of the Wazuh-oriented Random Forest. The AIT-ADS exploration also identified uncertain records; uncertain data was not treated as confirmed benign data.

## Repository layout

```text
Sentinels-SOC/
├── .gitignore
├── README.md
├── PUBLISHING.md
├── SECURITY.md
├── configuration/
│   ├── README.md
│   └── examples/
│       ├── docker-compose.example.yml
│       └── .env.example
├── dashboard/
│   ├── README.md
│   └── dashy-config.example.yml
├── docs/
│   ├── architecture.svg
│   ├── workflow.svg
│   ├── PROJECT_STATUS.md
│   └── REFERENCES.md
├── examples/
│   └── sample-alert-redacted.md
├── live-alerts/
│   ├── app.py
│   ├── README.md
│   └── .env.example
├── machine-learning/
│   ├── README.md
│   └── ml-service/
│       ├── main.py
│       ├── requirements.txt
│       └── README.md
└── workflows/
    ├── wazuh-alert-workflow.example.json
    ├── dashy-live-alerts.example.json
    └── README.md
```

The configuration and workflow files are sanitized examples. Workflow exports have credentials and instance-specific identifiers removed and are deliberately inactive. Replace placeholders and recreate credentials in your own environment before testing. The Docker Compose example is a lab template, not a production-hardened deployment.

## Setup overview

This repository documents the project and provides sanitized examples. Reproduction requires separate installation and configuration of the listed platforms.

1. Create the three VirtualBox networks and configure OPNsense routing/firewall rules.
2. Install Wazuh Manager/Indexer/Dashboard and enroll the target's Wazuh Agent.
3. Deploy the SOAR services with your own secrets and persistent volumes.
4. Configure n8n credentials, webhooks and the alert workflow.
5. Install the ML API dependencies and provide a compatible trained model file locally.
6. Configure Ollama and the local Llama model on the host.
7. Configure the Dashy dashboard and Python live-alert display service.

Detailed component notes are in each subdirectory. Do not copy private credentials or instance-specific configuration into a public repository.

## Current limitations and future work

**Not demonstrated as completed:** Telegram notification, Tailscale deployment, MTTD/MTTR measurements, a fully implemented Response Center, automatic response actions, and a complete AI assistant with unrestricted access to SOC records.

The sample Cortex alert showed a `Waiting` status, not a completed VirusTotal report. Successful SMTP email delivery was not verified. Final model-wide evaluation metrics for the Wazuh-oriented Random Forest were not available.

## Security and responsible use

This project is for education and defensive testing in an isolated lab that you own or are authorized to administer. Do not use test scenarios against systems without explicit permission. ML predictions and enrichment results are supporting information, not authoritative verdicts. Keep human review in the response process.

Never commit `.env` files, passwords, API keys, tokens, private certificates, unredacted logs, model binaries or private datasets. See [SECURITY.md](SECURITY.md), [PUBLISHING.md](PUBLISHING.md), and [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md).

## License

No license has been selected yet. A public repository is visible to others, but without a license, reuse and redistribution permissions are not automatically granted. Add a license only after choosing one.
