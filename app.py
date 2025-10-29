from flask import Flask, render_template, jsonify, request
from apscheduler.schedulers.background import BackgroundScheduler
import json
from monitor import check_urls

app = Flask(__name__)

# Scheduler: check every 30 sec
scheduler = BackgroundScheduler()
scheduler.add_job(func=check_urls, trigger="interval", seconds=30)
scheduler.start()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status")
def api_status():
    with open("status.json") as f:
        data = json.load(f)
    return jsonify(data)

@app.route("/api/urls", methods=["GET", "POST", "DELETE"])
def manage_urls():
    with open("config.json") as f:
        config = json.load(f)

    if request.method == "POST":
        new_url = request.json.get("url")
        if new_url and new_url not in config["urls"]:
            config["urls"].append(new_url)

    elif request.method == "DELETE":
        url_to_remove = request.json.get("url")
        if url_to_remove in config["urls"]:
            config["urls"].remove(url_to_remove)

    with open("config.json", "w") as f:
        json.dump(config, f, indent=4)

    return jsonify(config)

if __name__ == "__main__":
    check_urls()
    app.run(debug=True)
