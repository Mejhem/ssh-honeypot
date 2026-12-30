import json
import json
import sys
from collections import Counter

path = sys.argv[1]

events = Counter()
users, passwords, creds = Counter(), Counter(), Counter()
commands, hasshes, ips = Counter(), Counter(), Counter()
durations = []

with open(path) as f:
    for line in f:
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        ev = e.get("eventid", "")
        events[ev] += 1

        if ev == "cowrie.session.connect":
            ips[e.get("src_ip")] += 1
        elif ev in ("cowrie.login.failed", "cowrie.login.success"):
            users[e.get("username")] += 1
            passwords[e.get("password")] += 1
            creds[(e.get("username"), e.get("password"))] += 1
        elif ev == "cowrie.command.input":
            commands[e.get("input")] += 1
        elif ev == "cowrie.client.kex":
            hasshes[e.get("hassh")] += 1
        elif ev == "cowrie.session.closed":
            durations.append(float(e.get("duration", 0)))


def show(title, counter, n=5):
    print(f"\n== {title} ==")
    for item, count in counter.most_common(n):
        print(f"{count:5}  {item!r}")

print(f"events: {sum(events.values())}, sessions: {events['cowrie.session.connect']}")
show("event types", events, 10)
show("source IPs", ips)
show("usernames", users)
show("passwords", passwords)
show("username/password pairs", creds)
show("commands", commands)
show("client fingerprints (hassh)", hasshes)
if durations:
    print(f"\naverage session: {sum(durations) / len(durations):.1f}s")
