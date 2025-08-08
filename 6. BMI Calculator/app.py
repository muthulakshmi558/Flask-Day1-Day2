from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2> BMI Calculator</h2>
    <p>Usage: Go to <code>/bmi/weight_kg/height_m</code></p>
    <p>Example: <a href='/bmi/70/1.75'>/bmi/70/1.75</a></p>
    """

@app.route("/bmi/<float:weight>/<float:height>")
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
    elif 25 <= bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return f"""
    <h2>Your BMI Result</h2>
    <p>Weight: {weight} kg</p>
    <p>Height: {height} m</p>
    <p><b>BMI:</b> {bmi:.2f}</p>
    <p><b>Category:</b> {category}</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
