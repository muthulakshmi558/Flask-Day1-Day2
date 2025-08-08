from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
mood_entries = []

@app.route("/log-mood", methods=["GET"])
def log_mood():
    return render_template("log_mood.html")

@app.route("/mood-result", methods=["POST"])
def mood_result():
    name = request.form["name"]
    mood = request.form["mood"]
    reason = request.form["reason"]
    
    mood_entries.append({"name": name, "mood": mood.lower(), "reason": reason})
    return redirect(url_for('thank_you', name=name))

@app.route("/logs")
def logs():
    mood_filter = request.args.get("mood")
    if mood_filter:
        filtered = [entry for entry in mood_entries if entry["mood"] == mood_filter.lower()]
    else:
        filtered = mood_entries
    return render_template("logs.html", entries=filtered, filter=mood_filter)

@app.route("/thank-you/<name>")
def thank_you(name):
    latest_entry = next((e for e in reversed(mood_entries) if e["name"] == name), None)
    return render_template("thank_you.html", name=name, entry=latest_entry)

if __name__ == "__main__":
    app.run(debug=True)
