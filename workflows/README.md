# n8n workflow examples

These are sanitized workflow examples based on the Sentinels SOC lab.

- `wazuh-alert-workflow.example.json`: Wazuh webhook, field extraction, Ollama LLM branch, FastAPI ML request, MISP search, Cortex analyzer/job/report, unified enrichment, merge, TheHive alert and notification node.
- `dashy-live-alerts.example.json`: authenticated GET webhook, TheHive query for the ten newest alerts, field formatting and webhook response.

## Before importing or activating

1. Import the JSON as a new workflow into your own n8n instance.
2. Recreate and select your own credentials for Ollama, TheHive, MISP, Cortex, SMTP and webhook Basic Authentication.
3. Replace example hostnames with your own service addresses.
4. Set your Cortex organization and analyzer identifier.
5. Confirm the expected Wazuh webhook payload shape and test field extraction with harmless lab events.
6. Review the ML endpoint response and all merge inputs. Keep the ML classification advisory only.
7. Test enrichment error handling, TheHive alert creation and notification separately.
8. Keep the workflows inactive until all credentials and endpoints have been configured and tested.

Both JSON exports are deliberately marked `active: false`. Credentials and instance-specific references have been removed. These are examples, not turnkey deployments. Successful SMTP delivery was not verified in the project evidence.