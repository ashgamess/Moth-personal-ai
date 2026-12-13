# Security policy

## Supported versions

MOTH is currently distributed as a source checkout. Security fixes are made
on the default branch; no signed installer or stable binary release channel is
available yet.

## Reporting a vulnerability

Please do not report security issues in public issues. Use GitHub's private
vulnerability reporting for this repository when it is enabled. If private
reporting is unavailable, contact the repository maintainer privately before
sharing exploit details. Include the affected version or commit, impact, and a
reproduction that does not expose real credentials or personal data.

Do not include API keys, OAuth tokens, email contents, screenshots, or local
database files in reports. MOTH stores runtime state under `%LOCALAPPDATA%\MOTH`
on Windows by default.
