# Public repository publication notes

This repository is intended as a public, educational project record. Before adding further files:

- Review all source code, screenshots, workflow exports, configuration and documentation for secrets and private information.
- Never publish the actual `.env`, raw Docker Compose file, n8n credentials, API keys, passwords, private certificates, unredacted logs, or private datasets.
- Rotate any real credentials that were pasted into chats, terminal output or configuration files during development. Removing a secret in a later commit does not remove it from earlier Git history.
- Keep trained model binaries and datasets out unless file size, provenance, privacy and redistribution rights have been checked.
- Check that every image and copied asset is owned by you or licensed for redistribution.
- Select a license before inviting reuse. A public repository without a license does not automatically grant reuse rights.
- Test the sanitized example files in a disposable lab before using them in an active environment.

The Docker Compose example contains lab-oriented settings such as disabled Elasticsearch security and HTTP endpoints. Bind services only to trusted interfaces, restrict network access, and do not expose the stack directly to the public internet.