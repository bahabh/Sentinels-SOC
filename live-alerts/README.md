# Live SOC Alerts display

A small Python standard-library web application that retrieves recent TheHive alerts through an authenticated n8n webhook and renders a compact view for embedding in Dashy.

## Configuration

Set these environment variables in the runtime environment. Do not commit their real values.

- `SOC_ALERTS_WEBHOOK_URL`: n8n `soc-dashboard/alerts` webhook URL.
- `DASHY_ALERTS_AUTH`: full HTTP Authorization header value for the n8n webhook.
- `SOC_ALERTS_PORT`: optional listening port; defaults to `8090`.

The application retrieves the latest two alerts and refreshes the browser display every 30 seconds. It serves `/` for the HTML view and `/api/alerts` for JSON data.

## Run

Use Python 3, set the three environment variables, then start `app.py`. The project instance used port `8090` and embedded this application in Dashy with an iframe.

## Security notes

- Keep the Authorization value in an environment variable or secret manager, never in source code.
- Do not expose the service to untrusted networks without adding authentication and transport protection.
- The application is a read-only presentation layer; alert investigation and response remain in TheHive and under analyst control.
