# SSH Honeypot (Phase1)

A low-interaction TCP honeypot in Python that imitates an SSH service
and logs connection attempts as JSON lines.

## What it does
- Listens on a TCP port, sends a fake OpenSSH banner
- Logs time, source IP/port, and the client's first bytes (text + hex)
- Survives malformed inputs; handles silent clients with a timeout

## Architecture
PC --> Virtual NAT port forward --> Ubuntu Server VM --> honeypot.py

## Run
python3 honeypot.py

## Limitations
- Can't complete the SSH key exchange, so no credential capture
- Handles one connection at a time
- Source IPs are hidden behind VirtualBox NAT

## Roadmap
- Phase 2: Cowrie on a VPS to capture credentials and commands
- Phase 3: log analysis

## Disclaimer
Run only in an isolated environment you own.

## Phase 2: Cowrie
Installed Cowrie (pip, venv, dedicated unprivileged user) in the lab VM.
It performs the full SSH key exchange, so it logs credentials, commands,
and client fingerprints that my Phase 1 script could not capture.

## Status
- Phase 1: custom Python TCP honeypot (done)
- Phase 2: Cowrie, tested locally (done)
- Phase 3: log analysis, then VPS deployment
