from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        name = request.form.get("name")
        destination = request.form.get("destination")
        date = request.form.get("date")
        print(f"Booking: {name} -> {destination} on {date}")
        return redirect(url_for('confirm', name=name))
    return render_template("booking.html")

@app.route("/booking/confirm/<name>")
def confirm(name):
    return render_template("confirm.html", name=name)

@app.route("/deals")
def deals():
    destination = request.args.get("destination", "").lower()
    all_deals = {
        "paris": ["Eiffel Tour Discount", "Louvre Skip-the-Line"],
        "tokyo": ["Cherry Blossom Special", "Sushi Workshop"],
        "newyork": ["Broadway Combo", "Statue of Liberty Ferry"]
    }
    deals = all_deals.get(destination, [])
    return render_template("deals.html", destination=destination.title(), deals=deals)

if __name__ == "__main__":
    app.run(debug=True)
