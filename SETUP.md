# Setup notes

Lab environment: Ubuntu Server in a VirtualBox VM (NAT, port forward 2222 -> 2222),
Python 3.14.

## Phase 2: Install Cowrie

1. Install the venv module (Ubuntu packages it separately)
   ```
   sudo apt install -y python3-venv
   ```
2. Create an unprivileged user with no password login, so a compromise stays contained
   ```
   sudo adduser --disabled-password --gecos "" cowrie
   ```
3. Switch to that user
   ```
   sudo -u cowrie -i
   ```
4. Create a project folder to keep config, logs and the venv together
   ```
   mkdir ~/my-honeypot && cd ~/my-honeypot
   ```
5. Create a virtual environment so Cowrie's dependencies stay isolated from system Python
   ```
   python3 -m venv cowrie-env
   ```
6. Activate it (makes `python` and `pip` point to the venv)
   ```
   source cowrie-env/bin/activate
   ```
7. Update pip so newer packages install correctly
   ```
   python -m pip install --upgrade pip
   ```
8. Install Cowrie from PyPI
   ```
   python -m pip install cowrie
   ```
9. Generate the config file (etc/cowrie.cfg) and the log/download folders (var/)
   ```
   cowrie init
   ```
10. Start the honeypot (listens on port 2222)
    ```
    cowrie start
    ```

## Daily use

```
sudo -u cowrie -i
cd ~/my-honeypot
source cowrie-env/bin/activate
cowrie status        # also: cowrie start | stop | restart
```

## Testing (from the host PC)

```
ssh -p 2222 root@localhost
```

Events are written as JSON lines to `var/log/cowrie/cowrie.json`
(logins, commands, client fingerprints).

## Safety

- Runs under a dedicated unprivileged user, never as root
- VM stays behind NAT while testing; no personal data on the machine
- Raw logs are never committed (see .gitignore)
