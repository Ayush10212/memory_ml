from flask import Flask, render_template, request
from analysis import analyze_memory

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    emotions = None
    thoughts = None

    if request.method == "POST":
        memory_text = request.form.get("memory")
        if memory_text.strip():
            emotions, thoughts = analyze_memory(memory_text)

    return render_template("index.html", emotions=emotions, thoughts=thoughts)

if __name__ == "__main__":
    app.run(debug=True)
