from flask import Flask, request, redirect, url_for

app = Flask(__name__)

guests = []

@app.route("/rsvp", methods=["GET"])
def rsvp_form():
    return """
    <h2> Event RSVP</h2>
    <form method="POST" action="/rsvp-confirm">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>

        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>

        <label>Will you attend?</label><br>
        <select name="attending">
            <option value="yes">Yes</option>
            <option value="no">No</option>
        </select><br><br>

        <button type="submit">Submit</button>
    </form>
    """

@app.route("/rsvp-confirm", methods=["POST"])
def rsvp_confirm():
    name = request.form["name"]
    email = request.form["email"]
    attending = request.form["attending"]

    guests.append({
        "name": name,
        "email": email,
        "attending": attending
    })

    return redirect(url_for("thank_you", name=name))

@app.route("/thank-you/<name>")
def thank_you(name):
    return f"<h2> Thank you, {name}, for your response!</h2>"

@app.route("/guests")
def guest_list():
    attending_filter = request.args.get("attending")
    output = "<h2>👥 Guest List</h2>"

    filtered = guests
    if attending_filter:
        filtered = [g for g in guests if g["attending"].lower() == attending_filter.lower()]

    if filtered:
        for g in filtered:
            output += f"<p><b>{g['name']}</b> - {g['email']} - Attending: {g['attending']}</p><hr>"
    else:
        output += "<p>No guests found.</p>"

    return output

if __name__ == "__main__":
    app.run(debug=True)
