import re
import shutil
import socket
import tempfile
import threading
import time
import uuid
import webbrowser
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file
from yt_dlp import YoutubeDL

app = Flask(__name__)
ROOT = Path(tempfile.gettempdir()) / "video-downloader"


def cleanup():
    """Xóa file tạm cũ hơn 1 tiếng."""
    for d in ROOT.glob("*"):
        if time.time() - d.stat().st_mtime > 3600:
            shutil.rmtree(d, ignore_errors=True)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/download")
def download():
    data = request.get_json()
    url = str(data.get("url", "")).strip()
    if not re.match(r"https?://", url):
        return jsonify(error="Link không hợp lệ."), 400

    ROOT.mkdir(exist_ok=True)
    cleanup()
    job = str(uuid.uuid4())
    folder = ROOT / job
    opts = {
        "outtmpl": str(folder / "%(title).80s.%(ext)s"),
        "noplaylist": True,
        "playlist_items": "1",
        "js_runtimes": {"deno": {}, "node": {}},  # YouTube cần Deno hoặc Node
    }
    if data.get("type") == "mp3":
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}
        ]
    else:
        opts["format"] = "bestvideo*+bestaudio/best"
        opts["format_sort"] = ["vcodec:h264", "res", "acodec:aac"]  # máy nào cũng mở được
        opts["merge_output_format"] = "mp4"

    try:
        with YoutubeDL(opts) as ydl:
            ydl.download([url])
        file = next(folder.iterdir())
    except Exception as e:
        app.logger.exception("Download failed")
        shutil.rmtree(folder, ignore_errors=True)
        msg = re.sub(r"\x1b\[[0-9;]*m", "", str(e)) or "Không tìm thấy video."
        return jsonify(error=msg), 400
    return jsonify(file=f"/file/{job}", name=file.name)


@app.get("/file/<uuid:job>")
def get_file(job):
    folder = ROOT / str(job)
    file = next(folder.iterdir(), None) if folder.is_dir() else None
    if not file:
        return "File đã hết hạn, hãy tải lại.", 404
    return send_file(file, as_attachment=True)


if __name__ == "__main__":
    home = "http://127.0.0.1:5000"
    with socket.socket() as s:
        running = s.connect_ex(("127.0.0.1", 5000)) == 0
    if running:  # đã mở sẵn rồi thì chỉ mở lại trang
        webbrowser.open(home)
    else:
        threading.Timer(1, webbrowser.open, [home]).start()
        app.run(host="127.0.0.1", port=5000, threaded=True)
