from flask import Flask, request, redirect, url_for

app = Flask(__name__)

votes = []
user_votes = {}

@app.route("/poll", methods=["GET"])
def show_poll():
    return """
    <h2> Online Poll</h2>
    <form method="POST" action="/vote">
        <label>Your Name:</label><br>
        <input type="text" name="name" required><br><br>

        <label>Select Option:</label><br>
        <input type="radio" name="option" value="A" required> A<br>
        <input type="radio" name="option" value="B"> B<br>
        <input type="radio" name="option" value="C"> C<br><br>

        <button type="submit">Vote</button>
    </form>
    """

@app.route("/vote", methods=["POST"])
def handle_vote():
    name = request.form["name"]
    option = request.form["option"]

    votes.append(option)
    user_votes[name] = option

    return redirect(url_for("view_result"))

@app.route("/result")
def view_result():
    option_filter = request.args.get("option")
    count = 0

    if option_filter:
        count = votes.count(option_filter.upper())
        return f"<h2>✅ Votes for Option {option_filter.upper()}: {count}</h2>"
    else:
        summary = {
            "A": votes.count("A"),
            "B": votes.count("B"),
            "C": votes.count("C")
        }
        return f"""
        <h2> Poll Summary</h2>
        <p>Option A: {summary['A']}</p>
        <p>Option B: {summary['B']}</p>
        <p>Option C: {summary['C']}</p>
        """

@app.route("/voter/<name>")
def user_vote(name):
    vote = user_votes.get(name)
    if vote:
        return f"<h3>👤 {name} voted for Option {vote}</h3>"
    else:
        return f"<h3>❌ No vote found for {name}</h3>"

if __name__ == "__main__":
    app.run(debug=True)
