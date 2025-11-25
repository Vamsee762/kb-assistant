#!/usr/bin/env python3
import argparse, json, os, re, sys
from pathlib import Path
from difflib import get_close_matches

KB_DIR = Path(__file__).parent / "kb"
INDEX_FILE = KB_DIR / "index.json"

def load_index():
    if not INDEX_FILE.exists():
        print("KB not initialized. Run: python3 kb_assistant.py --init")
        sys.exit(1)
    with open(INDEX_FILE) as f:
        return json.load(f)

def read_md(path):
    try:
        return path.read_text()
    except:
        return ""

def score(query, text):
    q = query.lower().split()
    t = text.lower()
    return sum(t.count(w) for w in q)

def search_kb(query, index):
    results = []
    for entry in index["entries"]:
        content = read_md(KB_DIR / entry["file"])
        s = score(query, entry["title"] + " " + content)
        if s > 0:
            results.append((s, entry))
    results.sort(reverse=True, key=lambda x: x[0])
    return [e for _, e in results[:5]]

def symptom_mode(index):
    print("Symptom triage mode. Answer y/n.")
    candidates = index["entries"].copy()
    for q in index["symptom_questions"]:
        ans = input(q["q"] + " [y/N]: ").strip().lower()
        if ans == "y":
            candidates = [c for c in candidates if q["keyword"] in c["keywords"]]
    return candidates[:5]

def log_suggest(path, index):
    if not os.path.exists(path):
        print("Log not found.")
        return []
    text = open(path, errors="ignore").read().lower()
    hits = []
    for e in index["entries"]:
        for k in e["keywords"]:
            if k.lower() in text:
                hits.append(e)
                break
    seen = set()
    filtered = []
    for x in hits:
        if x["id"] not in seen:
            filtered.append(x)
            seen.add(x["id"])
    return filtered[:5]

def print_entry(e):
    print("="*70)
    print(e["id"], "-", e["title"])
    print("-"*70)
    print(read_md(KB_DIR / e["file"]))
    print("Keywords:", ", ".join(e["keywords"]))
    print("="*70)

def init_kb():
    KB_DIR.mkdir(exist_ok=True)
    index = {
        "entries": [
            {"id":"K001","title":"SSH Authentication Failures","file":"ssh.md","keywords":["ssh","auth","password","failed"]},
            {"id":"K002","title":"DNS Resolution Issues","file":"dns.md","keywords":["dns","nameserver","resolve"]},
            {"id":"K003","title":"Disk Full (/var)","file":"disk.md","keywords":["disk","full","space","df"]},
            {"id":"K004","title":"systemd Service Startup Failures","file":"systemd.md","keywords":["systemd","service","failed","journal"]}
        ],
        "symptom_questions":[
            {"q":"Login/authentication failures?","keyword":"auth"},
            {"q":"DNS/hostname issues?","keyword":"dns"},
            {"q":"Disk full or no-space errors?","keyword":"disk"},
            {"q":"Service failing to start?","keyword":"systemd"}
        ]
    }
    with open(INDEX_FILE,"w") as f:
        json.dump(index,f,indent=2)

    md_files = {
        "ssh.md": "# SSH Authentication Failures\nRun:\n```\njournalctl -u ssh -n 50\nsudo cat /var/log/auth.log | grep 'Failed'\n```\nFix passwords, unlock users, check sshd_config.\n",
        "dns.md": "# DNS Resolution Issues\nCheck `/etc/resolv.conf`, run:\n```\ndig google.com\nnslookup google.com\n```\nFix nameserver or network.\n",
        "disk.md": "# Disk Full\nCheck:\n```\ndf -h\nsudo du -sh /var/*\n```\nDelete logs or extend disk.\n",
        "systemd.md": "# systemd Service Failures\nRun:\n```\nsystemctl status <service>\njournalctl -u <service> -n 100\n```\nFix configs/permissions.\n"
    }
    for fn,content in md_files.items():
        open(KB_DIR/fn,"w").write(content)

    print("Sample KB created.")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--init", action="store_true")
    p.add_argument("--search")
    p.add_argument("--symptom", action="store_true")
    p.add_argument("--log")
    p.add_argument("--list", action="store_true")
    args = p.parse_args()

    if args.init:
        init_kb()
        return

    index = load_index()

    if args.list:
        for e in index["entries"]:
            print(e["id"], e["title"])
        return

    if args.search:
        hits = search_kb(args.search, index)
        for h in hits:
            print_entry(h)
        return

    if args.symptom:
        hits = symptom_mode(index)
        for h in hits:
            print_entry(h)
        return

    if args.log:
        hits = log_suggest(args.log, index)
        for h in hits:
            print_entry(h)
        return

    p.print_help()

if __name__ == "__main__":
    main()
