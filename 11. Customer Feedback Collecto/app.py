from flask import Flask, request, redirect, url_for

app = Flask(__name__)

feedback_list = []

@app.route("/feedback-form")
def feedback_form():
    return """
    <h2> Customer Feedback Form</h2>
    <form method="POST" action="/submit-feedback">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>
        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>
        <label>Message:</label><br>
        <textarea name="message" rows="4" cols="40" required></textarea><br><br>
        <button type="submit">Submit Feedback</button>
    </form>
    """

@app.route("/submit-feedback", methods=["POST"])
def submit_feedback():
    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    # Save to list
    feedback_list.append({
        "name": name,
        "email": email,
        "message": message
    })

    return redirect(url_for("thank_you"))

@app.route("/thank-you")
def thank_you():
    return "<h2>🙏 Thank you for your feedback!</h2><a href='/feedback-form'>Submit another</a>"

@app.route("/feedbacks")
def show_feedbacks():
    user = request.args.get("user")
    result = ""

    if user:
        filtered = [f for f in feedback_list if f["name"].lower() == user.lower()]
        if filtered:
            for fb in filtered:
                result += f"<p><b>{fb['name']}:</b> {fb['message']}</p><hr>"
        else:
            result = "<p>No feedbacks from this user.</p>"
    else:
        for fb in feedback_list:
            result += f"<p><b>{fb['name']}:</b> {fb['message']}</p><hr>"

    return f"<h2>📋 All Feedbacks</h2>{result}"

@app.route("/user/<username>")
def user_feedback(username):
    filtered = [f for f in feedback_list if f["name"].lower() == username.lower()]
    result = ""
    if filtered:
        for fb in filtered:
            result += f"<p><b>{fb['name']}:</b> {fb['message']}</p><hr>"
    else:
        result = "<p>No feedbacks from this user.</p>"

    return f"<h2>👤 Feedback from {username}</h2>{result}"

# Run server
if __name__ == "__main__":
    app.run(debug=True)
