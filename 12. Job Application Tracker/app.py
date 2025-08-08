from flask import Flask, request, redirect, url_for

app = Flask(__name__)

# In-memory application storage
applications = []

# 1. Show application form
@app.route("/apply")
def apply_form():
    return """
    <h2>💼 Job Application Form</h2>
    <form method="POST" action="/submit-application">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>
        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>
        <label>Position:</label><br>
        <input type="text" name="position" required><br><br>
        <button type="submit">Apply</button>
    </form>
    """

# 2. Submit form → redirect
@app.route("/submit-application", methods=["POST"])
def submit_application():
    name = request.form["name"]
    email = request.form["email"]
    position = request.form["position"]

    applications.append({
        "name": name,
        "email": email,
        "position": position
    })

    return redirect(url_for("application_status"))

# 3. Show confirmation
@app.route("/application-status")
def application_status():
    return "<h3>✅ Application submitted successfully!</h3><a href='/apply'>Submit another</a>"

# 4. Filter applications by position
@app.route("/applications")
def view_applications():
    position = request.args.get("position")
    output = "<h2>📋 Applications</h2>"

    if position:
        filtered = [a for a in applications if a["position"].lower() == position.lower()]
        if filtered:
            for a in filtered:
                output += f"<p><b>{a['name']} ({a['email']})</b> - {a['position']}</p><hr>"
        else:
            output += "<p>No applications for this position.</p>"
    else:
        for a in applications:
            output += f"<p><b>{a['name']} ({a['email']})</b> - {a['position']}</p><hr>"

    return output

# 5. Dynamic route – applicant by name
@app.route("/applicant/<name>")
def applicant_details(name):
    user_apps = [a for a in applications if a["name"].lower() == name.lower()]
    if user_apps:
        result = ""
        for a in user_apps:
            result += f"<p><b>Name:</b> {a['name']}<br><b>Email:</b> {a['email']}<br><b>Position:</b> {a['position']}</p><hr>"
        return f"<h2>👤 Applicant Details for {name}</h2>{result}"
    else:
        return f"<h3>No application found for {name}</h3>"

# Run server
if __name__ == "__main__":
    app.run(debug=True)
