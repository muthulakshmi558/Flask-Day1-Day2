from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    current_hour = datetime.now().hour
    if 9 <= current_hour < 18:
        status = "<b>We are open!</b>"
    else:
        status = "<b>Closed</b>"

    return f"""
        <html>
            <body>
                <h2>Business Hours Status</h2>
                <p>{status}</p>
                <hr>
                <p>Current Server Time: {datetime.now().strftime('%H:%M:%S')}</p>
            </body>
        </html>
    """

@app.route("/contact")
def contact():
    return """
        <html>
            <body>
                <h2>Contact Us</h2>
                <p><b>Email:</b> support@example.com</p>
                <p><b>Phone:</b> +91-9876543210</p>
                <hr>
                <p>Available 24/7 via Email</p>
            </body>
        </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
