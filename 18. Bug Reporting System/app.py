from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

bugs = []
bug_id_counter = 1

@app.route("/report", methods=["GET"])
def report():
    return render_template("report.html")

@app.route("/submit-report", methods=["POST"])
def submit_report():
    global bug_id_counter
    title = request.form["title"]
    description = request.form["description"]
    priority = request.form["priority"]

    bug = {
        "id": bug_id_counter,
        "title": title,
        "description": description,
        "priority": priority
    }

    bugs.append(bug)
    bug_id_counter += 1
    return redirect(url_for("report_confirm"))

@app.route("/report-confirm")
def report_confirm():
    return render_template("confirm.html")

@app.route("/bugs")
def bug_list():
    priority = request.args.get("priority")
    if priority:
        filtered = [b for b in bugs if b["priority"].lower() == priority.lower()]
    else:
        filtered = bugs
    return render_template("bugs.html", bugs=filtered, filter=priority)

@app.route("/bug/<int:id>")
def bug_detail(id):
    bug = next((b for b in bugs if b["id"] == id), None)
    if not bug:
        return "<h3>Bug not found</h3>", 404
    return render_template("bug_detail.html", bug=bug)

if __name__ == "__main__":
    app.run(debug=True)
