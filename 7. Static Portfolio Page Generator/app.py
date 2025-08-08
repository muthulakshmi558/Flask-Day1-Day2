from flask import Flask

app = Flask(__name__)

# Dummy data for portfolio
profiles = {
    "muthu": {
        "name": "Muthu lakshmi",
        "bio": "Full Stack Developer with experience in React, Flask, and SQL.",
        "skills": ["Python", "Flask", "React", "SQL", "Tailwind CSS"],
        "projects": [
            {"name": "Flavour Theory", "description": "Recipe course website"},
            {"name": "Baby Product Store", "description": "E-commerce app using React"},
        ]
    },
    "sara": {
        "name": "Sara K",
        "bio": "UI/UX Designer specialized in mobile app prototyping.",
        "skills": ["Figma", "Adobe XD", "HTML", "CSS"],
        "projects": [
            {"name": "Fitness Tracker UI", "description": "Clean UI for mobile fitness app"},
            {"name": "Finance Dashboard", "description": "Responsive dashboard layout"},
        ]
    }
}

# Route: /portfolio/<name>
@app.route("/portfolio/<string:name>")
def portfolio(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h3>No profile found for '{name}'</h3>"

    return f"""
        <h1>{user['name']}</h1>
        <p>{user['bio']}</p>
        <hr>
        <p>See <a href='/portfolio/{name}/skills'>Skills</a> and <a href='/portfolio/{name}/projects'>Projects</a></p>
    """

# Route: /portfolio/<name>/skills
@app.route("/portfolio/<string:name>/skills")
def skills(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h3>No skills found for '{name}'</h3>"

    skill_list = "".join(f"<li>{skill}</li>" for skill in user['skills'])
    return f"""
        <h2>{user['name']}'s Skills</h2>
        <ul>{skill_list}</ul>
        <p><a href='/portfolio/{name}'>Back to profile</a></p>
    """

# Route: /portfolio/<name>/projects
@app.route("/portfolio/<string:name>/projects")
def projects(name):
    user = profiles.get(name.lower())
    if not user:
        return f"<h3>No projects found for '{name}'</h3>"

    rows = "".join(f"<tr><td>{proj['name']}</td><td>{proj['description']}</td></tr>" for proj in user['projects'])

    return f"""
        <h2>{user['name']}'s Projects</h2>
        <table border='1' cellpadding='10'>
            <tr><th>Project</th><th>Description</th></tr>
            {rows}
        </table>
        <p><a href='/portfolio/{name}'>Back to profile</a></p>
    """

if __name__ == "__main__":
    app.run(debug=True)
