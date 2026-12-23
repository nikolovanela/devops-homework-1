import os
import redis
from flask import Flask, render_template
from redis.backoff import NoBackoff
from redis.retry import Retry

app = Flask(__name__)

db = redis.Redis(
    host=os.environ.get("REDIS_HOST", "localhost"),
    password=os.environ.get("REDIS_PASSWORD"),
    decode_responses=True,
    socket_connect_timeout=1,
    socket_timeout=1,
    retry=Retry(NoBackoff(), 0),
)

@app.get("/")
def index():
    visits = db.incr("visits")
    return render_template("index.html", visits=visits)

@app.get("/health")
def health():
    db.ping()
    return {"status": "Healthy"}

@app.errorhandler(redis.RedisError)
def redis_unavailable(error):
    app.logger.error("Redis error: %s", error)
    return {"status": "unavailable"}, 503