from flask import Flask, render_template, send_from_directory, request, url_for, redirect, flash, abort, session
from dotenv import load_dotenv
import os
from datetime import timedelta
import time

end = 0
status = "paused"
game_var = {
    "status": status,
    "remaining": 0,
    "deadline": end,
    "time": 0
}
app = Flask(__name__, static_folder="static")
load_dotenv(".env")
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=timedelta(hours=2),
)
@app.route("/")
def index():
    return render_template("index.html", page="home")

@app.route("/game")
def game():
    return render_template("game.html", page="game",  game=game_var)

@app.route("/check_code", methods=["POST"])
def check_code():
    code = request.form.get("combination")
    check_code = os.getenv("CODE")
    if code == check_code:
        return redirect(url_for("won"))
    else:
        return redirect(url_for("index"))
@app.route("/api/start")
def start():
    current = time.time()
    global end
    global status
    end = current + 1560
    status = "running"
    game_var["deadline"] = end
    game_var["remaining"] = end - current
    game_var["status"] = status
    return redirect(url_for("admin"))
@app.get("/api/game-state")
def game_state():
    if game_var["status"] != "paused":
        current = time.time()
        left = game_var["deadline"] - current
        game_var["remaining"] = left
        minutes, seconds = divmod(game_var["remaining"], 60)
        game_var["timer"] = f"{minutes:02}:{seconds:02}"
    return game_var
@app.route("/timer_control", methods=["POST"])
def timer_control():
    if request.form.get("action") == "start":
        game_var["status"] = "start"

    elif request.form.get("action") == "paused":
        game_var["status"] = "paused"
    else:
        game_var["deadline"] = time.time() + 1560
        game_var["remaining"] = 1560
    return redirect(url_for("admin"))
@app.route("/admin")
def admin():
    return render_template("admin.html", page="admin", game_var=game_var)
@app.route("/won")
def won():
    return render_template("success.html")
if __name__ == "__main__":
    app.run(debug=True)
