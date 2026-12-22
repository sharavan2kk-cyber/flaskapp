from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/privacy")
def privacy():
    return "<h1>Privacy Policy</h1><p>This app respects user privacy and does not sell personal data.</p>"

@app.route("/.well-known/assetlinks.json")
def assetlinks():
    return send_from_directory("static/.well-known", "assetlinks.json")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
