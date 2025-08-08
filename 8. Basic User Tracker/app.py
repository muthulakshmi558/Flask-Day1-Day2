from flask import Flask

app = Flask(__name__)

@app.route("/user/<string:name>")
def user(name):
    print(f"Accessed /user/{name}")  
    return f"<h2>Welcome, {name}!</h2>"

@app.route("/user/<string:name>/location/<string:city>")
def user_location(name, city):
    print(f"Accessed /user/{name}/location/{city}")  
    return f"<p>Hi <b>{name}</b>, how is <i>{city}</i>?</p>"

if __name__ == "__main__":
    app.run(debug=True)
