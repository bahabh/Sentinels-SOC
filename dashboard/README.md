# Dashy dashboard

The Sentinels SOC dashboard groups service links into Incident & Monitoring, Threat Intelligence, Automation & Response, AI Assistant, Date & Time, and Live SOC Alerts.

The sanitized [Dashy configuration example](dashy-config.example.yml) documents the layout and visual customization. Replace all `YOUR-*` placeholders and add your own icon assets before deploying it.

The Response Center entry is a placeholder for future analyst-approved response functionality, not an implemented response engine. The live-alert iframe points to the separate Python service in [live-alerts](../live-alerts/).