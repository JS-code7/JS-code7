# Security Policy

## Scope

This repository contains public profile content, deterministic asset generators, and metadata/validation automation. It must never contain credentials or private keys.

## Reporting

Please do not disclose secrets or sensitive data in public issues. Report suspected security problems through GitHub's private reporting mechanism for this repository when enabled, or contact the maintainer through the verified email on the profile.

## Repository rules

- Never commit API tokens, private keys, `.env` files, or credential exports.
- GitHub Actions should use the minimum permission set required by each workflow.
- Generated files must remain derived from public repository/profile metadata.
