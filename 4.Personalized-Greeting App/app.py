from flask import Flask

app = Flask(__name__)

@app.route("/hello/<string:name>")
def hello(name):
    return f"<h2>Hello, {name.capitalize()}!</h2>"

@app.route("/greet/<string:name>/<string:time>")
def greet(name, time):
    time = time.lower()
    if time in ["morning", "am"]:
        greeting = "Good Morning"
    elif time in ["evening", "pm"]:
        greeting = "Good Evening"
    elif time in ["afternoon"]:
        greeting = "Good Afternoon"
    else:
        greeting = "Hello"

    return f"<h2>{greeting}, {name.capitalize()}!</h2>"

if __name__ == "__main__":
    app.run(debug=True)
