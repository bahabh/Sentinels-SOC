# Configuration examples

This directory contains sanitized templates for the SOAR Docker stack.

- [docker-compose.example.yml](examples/docker-compose.example.yml): example based on services used in the lab.
- [.env.example](examples/.env.example): placeholder variables only; replace every `CHANGE_ME` value locally.

The original deployment configuration shared during project preparation contained literal credentials and secrets. It has **not** been copied into this repository. Rotate any real credentials that were exposed in chat or local files before using a public repository. Never commit your actual `.env` file.

The example Compose file uses placeholders and localhost as its default bind address. Adjust the bind address and service URLs for your own isolated lab. The upstream deployment used some floating image tags; pin tested versions or image digests before relying on this template for reproducible deployment.

Cortex may need Docker socket access for Docker-based analyzers. Access to `/var/run/docker.sock` grants substantial control over the Docker host; retain that mount only when required and only in a trusted lab.
