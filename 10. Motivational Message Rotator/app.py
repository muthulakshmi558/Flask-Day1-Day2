from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Push yourself, because no one else is going to do it for you.",
    "Dream it. Believe it. Build it.",
    "Don’t stop when you’re tired. Stop when you’re done.",
    "Work hard in silence. Let success make the noise.",
    "Do something today that your future self will thank you for.",
    "Great things never come from comfort zones.",
    "The harder you work for something, the greater you’ll feel when you achieve it."
]

@app.route("/message")
def random_message():
    quote = random.choice(quotes)
    return f"""
    <div style='
        font-family: Poppins, sans-serif;
        background: #f0f8ff;
        padding: 40px;
        margin: 50px auto;
        width: 60%;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);'>
        <h2 style='color: #2c3e50;'>💬 Your Motivation</h2>
        <p style='font-size: 1.5rem; color: #34495e;'>{quote}</p>
    </div>
    """

# Route 2: Quote by Index
@app.route("/message/<int:index>")
def message_by_index(index):
    if 0 <= index < len(quotes):
        quote = quotes[index]
        return f"""
        <div style='
            font-family: Poppins, sans-serif;
            background: #fff0f5;
            padding: 40px;
            margin: 50px auto;
            width: 60%;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);'>
            <h2 style='color: #8e44ad;'>🎯 Selected Quote</h2>
            <p style='font-size: 1.5rem; color: #663399;'>{quote}</p>
        </div>
        """
    else:
        return "<h3 style='color:red;'>Invalid index! Please use index 0 to 6.</h3>"

if __name__ == "__main__":
    app.run(debug=True)
