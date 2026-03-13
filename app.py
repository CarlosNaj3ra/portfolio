from flask import Flask, render_template, request

app = Flask(__name__)

security_projects = [
    {
        "title": "Port Scanner",
        "description": "Python tool that scans open ports on a target host."
    },
    {
        "title": "Web Vulnerability Scanner",
        "description": "Checks HTTP headers and common vulnerabilities."
    }
]

soc_tools = [
    {
        "title": "Log Analyzer",
        "description": "Detects suspicious login attempts in logs."
    },
    {
        "title": "Brute Force Detector",
        "description": "Identifies repeated login attempts from the same IP."
    }
]

qa_projects = [
    {
        "title": "API Tester",
        "description": "Automated tests for REST APIs."
    },
    {
        "title": "Web Automation Tests",
        "description": "Automated UI testing using Selenium."
    }
]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/security")
def security():
    return render_template("security.html", projects=security_projects)


@app.route("/soc")
def soc():
    return render_template("soc.html", tools=soc_tools)


@app.route("/qa")
def qa():
    return render_template("qa.html", projects=qa_projects)


@app.route("/contact", methods=["GET","POST"])
def contact():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        print("New message:", name, email, message)

    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)