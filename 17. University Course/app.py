from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

all_courses = [
    {"code": "CS101", "title": "Intro to CS", "dept": "CS"},
    {"code": "CS201", "title": "Data Structures", "dept": "CS"},
    {"code": "EE101", "title": "Circuits", "dept": "EE"},
    {"code": "ME101", "title": "Thermodynamics", "dept": "ME"}
]

@app.route("/courses")
def courses():
    dept = request.args.get("dept")
    if dept:
        filtered = [c for c in all_courses if c["dept"] == dept.upper()]
    else:
        filtered = all_courses
    return render_template("courses.html", courses=filtered, dept=dept)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        student_name = request.form.get("name")
        course_code = request.form.get("course")
        print(f"Registering {student_name} for {course_code}")
        return redirect(url_for('confirm', name=student_name))
    return render_template("register.html", courses=all_courses)

@app.route("/confirm-registration/<name>")
def confirm(name):
    return render_template("confirm.html", name=name)

if __name__ == "__main__":
    app.run(debug=True)
