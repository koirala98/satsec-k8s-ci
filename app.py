from __future__ import annotations
from flask import Flask, jsonify, send_from_directory
import time, math, random, threading

app = Flask(__name__, static_url_path="", static_folder="static")

rng = random.Random(42)
state = {
    "seq": 0,
    "t": time.time(),
    "ang": 0.0,
    "ang_rate": 2*math.pi / (92*60),
    "altitude": 400.0,
    "velocity": 7.66,
    "temp": 25.0,
    "battery": 100.0,
    "alerts": [],
    "last": {}
}

def step():
    state["seq"] += 1
    dt = 1.0
    state["ang"] += state["ang_rate"] * dt * (1 + 0.001*rng.uniform(-1,1))
    state["altitude"] += 0.002*rng.uniform(-1,1)
    state["velocity"] += 0.001*rng.uniform(-1,1)
    state["temp"] += 0.02*rng.uniform(-1,1)
    state["battery"] = max(0.0, state["battery"] - 0.005*dt + 0.002*rng.uniform(-1,1))

    pos_x = (6371 + state["altitude"]) * math.cos(state["ang"])
    pos_y = (6371 + state["altitude"]) * math.sin(state["ang"])

    payload = {
        "seq": state["seq"],
        "ts": time.time(),
        "pos_x": round(pos_x,3),
        "pos_y": round(pos_y,3),
        "altitude": round(state["altitude"],3),
        "velocity": round(state["velocity"],3),
        "temp": round(state["temp"],3),
        "battery": round(state["battery"],3),
    }

    # Simple rule checks (kinematics)
    alerts = []
    if state["last"]:
        dv = abs(payload["velocity"] - state["last"]["velocity"])
        dalt = abs(payload["altitude"] - state["last"]["altitude"])
        if dv > 0.08: alerts.append(f"Δv {dv:.2f} km/s")
        if dalt > 1.5: alerts.append(f"Δalt {dalt:.2f} km")
    state["last"] = payload
    state["alerts"] = alerts
    return payload, alerts

def loop():
    while True:
        step()
        time.sleep(1.0)

threading.Thread(target=loop, daemon=True).start()

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/live")
def api_live():
    return jsonify({"frame": state["last"], "alerts": state["alerts"]})

if __name__ == "__main__":
    app.run(debug=False, port=5000)
