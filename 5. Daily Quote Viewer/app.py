from flask import Flask
from datetime import datetime

app = Flask(__name__)

quotes = {
    "monday": "Start your week strong ",
    "tuesday": "Keep pushing forward ",
    "wednesday": "Halfway to success! ",
    "thursday": "Stay focused, stay fierce ",
    "friday": "Finish strong, weekend awaits ",
    "saturday": "Recharge and relax ",
    "sunday": "Plan, reflect, and grow "
}

def styled_quote(text):
    return f"""
    <html>
        <body style="font-family: Poppins, sans-serif; background-color: #f0f8ff; text-align: center; margin-top: 100px;">
            <div style="display: inline-block; padding: 20px; border: 2px solid #00B4D8; border-radius: 10px;">
                <h2 style="color: #0077b6;">📜 Quote of the Day</h2>
                <p style="font-size: 24px; color: #023e8a;">{text}</p>
            </div>
        </body>
    </html>
    """

@app.route("/")
def home():
    today = datetime.now().strftime("%A").lower()  
    quote = quotes.get(today, "No quote found.")
    return styled_quote(quote)

@app.route("/quote/<string:day>")
def quote_by_day(day):
    quote = quotes.get(day.lower())
    if quote:
        return styled_quote(quote)
    else:
        return styled_quote("No quote found for that day.")

if __name__ == "__main__":
    app.run(debug=True)
