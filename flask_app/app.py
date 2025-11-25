from flask import Flask, render_template, request, send_from_directory, abort
from pathlib import Path
import json, shutil, os, re

APP_DIR = Path(__file__).parent
KB_DIR = APP_DIR.parent / "kb"
INDEX_FILE = KB_DIR / "index.json"

RESUME_SRC = Path("/mnt/data/superset_file_1763920509104.pdf")
RESUME_DST = APP_DIR / "static" / RESUME_SRC.name

app = Flask(
    __name__,
    template_folder=str(APP_DIR / "templates"),
    static_folder=str(APP_DIR / "static")
)

# Setup actions (replaces removed before_first_request)
if RESUME_SRC.exists():
    try:
        shutil.copy2(RESUME_SRC, RESUME_DST)
    except:
        pass

def load_index():
    if not INDEX_FILE.exists():
        return {"entries": [], "symptom_questions": []}
    with open(INDEX_FILE, "r") as f:
        return json.load(f)

def read_md(fname):
    p = KB_DIR / fname
    try:
        return p.read_text(encoding="utf-8")
    except:
        return ""

def score_text(query, text):
    qwords = re.findall(r"\w+", query.lower())
    t = text.lower()
    return sum(t.count(w) for w in qwords)

@app.route("/")
def index():
    idx = load_index()
    q = request.args.get("q", "").strip()
    results = []

    if q:
        for e in idx["entries"]:
            content = read_md(e["file"])
            s = score_text(q, e["title"] + " " + content)
            if s > 0:
                results.append((s, e))
        results.sort(key=lambda x: x[0], reverse=True)
        results = [e for _, e in results]
    else:
        results = idx["entries"]

    return render_template(
        "index.html",
        entries=results,
        query=q,
        resume_present=RESUME_DST.exists()
    )

@app.route("/article/<aid>")
def article(aid):
    idx = load_index()
    ent = next((e for e in idx["entries"] if e["id"] == aid), None)
    if not ent:
        abort(404)

    content = read_md(ent["file"])
    return render_template(
        "article.html",
        entry=ent,
        content=content,
        resume_present=RESUME_DST.exists()
    )

@app.route("/symptom", methods=["GET", "POST"])
def symptom():
    idx = load_index()

    if request.method == "POST":
        selected = []
        for q in idx["symptom_questions"]:
            key = q["keyword"]
            if request.form.get(key) == "on":
                selected.append(key)

        hits = []
        for e in idx["entries"]:
            if any(k in e["keywords"] for k in selected):
                hits.append(e)

        return render_template(
            "index.html",
            entries=hits,
            query="",
            symptom_mode=True,
            resume_present=RESUME_DST.exists()
        )

    return render_template(
        "symptom.html",
        questions=idx["symptom_questions"],
        resume_present=RESUME_DST.exists()
    )

@app.route("/static/<path:filename>")
def static_file(filename):
    return send_from_directory(str(APP_DIR / "static"), filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
