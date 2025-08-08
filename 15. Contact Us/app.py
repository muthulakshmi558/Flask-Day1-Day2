from flask import Flask, request, redirect, url_for, flash, render_template
from flask import get_flashed_messages

app = Flask(__name__)
app.secret_key = 'boss_secret_123'  # Needed for flash messages

# 💬 Contact Form
@app.route("/contact", methods=["GET"])
def contact_form():
    flash_messages = get_flashed_messages()
    return render_template("contact.html", flash_messages=flash_messages)

# ✅ Submit Form (POST)
@app.route("/submit", methods=["POST"])
def handle_submit():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")
    department = request.form.get("department")

    source = request.args.get("source", "unknown")

    print(f"Name: {name}, Email: {email}, Dept: {department}, Source: {source}")
    
    flash("Thank you! Your message has been sent.")
    return redirect(url_for("thank_you"))

# 🎉 Thank You Page
@app.route("/contact/thank-you")
def thank_you():
    return render_template("thank_you.html")

# 🏢 Dynamic Department Page
@app.route("/contact/<department>")
def contact_department(department):
    return f"<h2>Contacting {department.capitalize()} Department</h2><p>Please use the <a href='/contact'>contact form</a>.</p>"

# Run app
if __name__ == "__main__":
    app.run(debug=True)
