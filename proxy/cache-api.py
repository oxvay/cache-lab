import json
import os

import redis
import requests
from flask import Flask, jsonify, request

app = Flask(__name__)
cache = redis.Redis(
    host="192.168.8.138",
    password=os.environ["REDIS_PASSWORD"],
    decode_responses=True,
    socket_timeout=3,
    socket_connect_timeout=3,
)

@app.route("/user")
def get_user():
    user_id = request.args.get("id", type=int)
    if user_id is None or not 1 <= user_id <= 2147483647:
        return jsonify(error="invalid id"), 400

    key = f"user:{user_id}"
    cached = cache.get(key)
    if cached is not None:
        return jsonify(cached=True, user=json.loads(cached))

    response = requests.get(
        "http://192.168.8.136:8080/user", params={"id": user_id}, timeout=3
    )
    if response.status_code != 200:
        return response.text, response.status_code

    cache.setex(key, 60, response.text)
    return jsonify(cached=False, user=response.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
