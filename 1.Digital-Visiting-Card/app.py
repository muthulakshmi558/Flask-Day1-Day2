from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/skills/<name>")
def skills(name):
    skill_data = {
        "muthu": ["HTML", "CSS", "JavaScript", "React", "Python", "Flask"],
        "john": ["Java", "Spring Boot", "MySQL"],
        "sara": ["UI/UX", "Figma", "Adobe XD"]
    }

    skills_list = skill_data.get(name.lower())
    if skills_list:
        return f"<h2>Skills for {name.capitalize()}:</h2><ul>" + "".join(f"<li>{skill}</li>" for skill in skills_list) + "</ul>"
    else:
        return f"<h2>No skills found for {name}</h2>"

if __name__ == "__main__":
    app.run(debug=True)
