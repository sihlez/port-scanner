# Port Scanner

A simple Python port scanner that checks if common ports are open on a host.

## What is a Port?
Think of a computer like a house. The IP address is the house address, and a port is a door in that house. This tool knocks on 6 doors and tells you which ones are open.

## Ports Checked
- **21** - FTP (File Transfer)
- **22** - SSH (Remote Control)
- **80** - HTTP (Website, no lock)
- **443** - HTTPS (Website, with lock)
- **53** - DNS (Phonebook)
- **8080** - Alternative HTTP / Proxy

## How It Works
Uses Python's `socket` module to try to connect to each port:
- If it connects = Port is OPEN
- If it fails = Port is CLOSED
- Uses `try / except / finally` so it never crashes and always closes the socket
- Uses a 2 second timeout so it doesn't freeze on closed ports

## How to Run
```bash
python portcheck.py
