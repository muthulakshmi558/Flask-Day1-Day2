from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

serial_data = {
    "ABC123": "Valid till 2026-12-31",
    "XYZ789": "Expired on 2023-06-15",
    "PQR456": "Valid till 2025-08-10"
}

product_warranty = {
    "laptop": "2 years warranty from purchase date",
    "phone": "1 year manufacturer warranty",
    "headphones": "6 months replacement warranty"
}

@app.route("/check-warranty", methods=["GET"])
def check_warranty():
    return render_template("check.html")

@app.route("/check-warranty", methods=["POST"])
def submit_warranty():
    serial = request.form["serial"]
    return redirect(url_for("warranty_result", serial=serial))

@app.route("/result")
def warranty_result():
    serial = request.args.get("serial")
    status = serial_data.get(serial.upper(), "Serial number not found.")
    return render_template("result.html", serial=serial, status=status)

@app.route("/warranty/<product>")
def product_info(product):
    info = product_warranty.get(product.lower(), "No warranty info found.")
    return render_template("product_warranty.html", product=product, info=info)

if __name__ == "__main__":
    app.run(debug=True)
