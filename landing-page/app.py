from flask import Flask, render_template

app = Flask(__name__, static_folder="public/static", static_url_path="/static")

# ---- Edit these ----
APP_URL = "https://snapclass-sc.streamlit.app/"
AUTHOR_NAME = "Diya Sharma"
GITHUB_URL = "https://github.com/Diya-Sharma-DS/snapclass"
LINKEDIN_URL = "https://www.linkedin.com/in/diyashma/"
# --------------------


@app.route("/")
def index():
    return render_template(
        "index.html",
        app_url=APP_URL,
        author=AUTHOR_NAME,
        github=GITHUB_URL,
        linkedin=LINKEDIN_URL,
    )


if __name__ == "__main__":
    app.run(debug=True)
