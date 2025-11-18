from flask import Flask, Response
import time, os

app = Flask(__name__)

ascii_dir = "ascii"
frames = []
for fn in sorted(os.listdir(ascii_dir)):
    with open(os.path.join(ascii_dir, fn), "r", encoding="utf-8") as f:
        frames.append(f.read())

@app.route("/")
def stream():
    def generate():
        while True:
            for frame in frames:
                yield "\033[H\033[J" + frame + "\n"
                time.sleep(0.08)
    return Response(generate(), mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
