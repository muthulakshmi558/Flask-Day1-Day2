from flask import Flask

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return """
        <html>
            <body>
                <h2>Enter your banner text</h2>
                <p>Try this example: <a href='/banner/Hello'>Banner Hello</a></p>
            </body>
        </html>
    """

# /banner/<text> Route - default <h1>
@app.route("/banner/<string:text>")
def banner(text):
    return f"""
        <html>
            <body>
                <h1>{text}</h1>
            </body>
        </html>
    """

# /banner/<text>/<size> Route - dynamic h1 to h6
@app.route("/banner/<string:text>/<string:size>")
def banner_with_size(text, size):
    size = size.lower()
    valid_sizes = ["h1", "h2", "h3", "h4", "h5", "h6"]
    
    if size not in valid_sizes:
        return f"<p>Invalid size '{size}'. Use h1 to h6 only.</p>"

    return f"""
        <html>
            <body>
                <{size}>{text}</{size}>
            </body>
        </html>
    """

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
