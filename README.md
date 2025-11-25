# KB Assistant (CLI + Flask Web UI)

A lightweight troubleshooting Knowledge Base system built for Linux and Technical Support workflows.  
Includes a CLI assistant, a web-based search UI, and 24 Markdown KB articles.

## Features
- Keyword search (CLI + Web)
- Symptom-based triage
- KB article viewer
- 24 Linux/Network/Disk/SSH/systemd runbooks
- Simple Flask UI
- Markdown-based KB entries
- Works on WSL/Linux

## Run (CLI)
python3 kb_assistant.py --search "ssh failed"
python3 kb_assistant.py --symptom
python3 kb_assistant.py --log /var/log/syslog
python3 kb_assistant.py --list

## Run (Web UI)
cd flask_app
python3 app.py

Then open:
http://localhost:5000/

## Project Structure
kb_assistant/
├── kb/                 (24 markdown KB files)
├── index.json          (KB index + routing)
├── kb_assistant.py     (CLI tool)
└── flask_app/
    ├── app.py          (Flask server)
    ├── templates/      (HTML templates)
    └── static/         (CSS, resume, assets)

## Add New KB Entry
1. Create a .md file in kb/
2. Add a block inside "entries" in index.json:

{
  "id": "K025",
  "title": "Issue Title",
  "file": "issue.md",
  "keywords": ["tag1", "tag2"]
}

## Install Dependencies
pip install flask

## Summary
A complete knowledge base system with CLI + Web UI built for Linux troubleshooting.
