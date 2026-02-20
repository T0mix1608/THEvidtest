from fastapi import FastAPI
import cv2
import numpy as np
import requests
import os

app = FastAPI()

VIDEO_URL = "https://github.com/T0mix1608/vidtest/raw/refs/heads/main/video.mp4"
LOCAL_FILE = "/tmp/video.mp4"

def download_video():
    r = requests.get(VIDEO_URL)
    with open(LOCAL_FILE, "wb") as f:
        f.write(r.content)  # This will overwrite the file if it exists

download_video()

cap = cv2.VideoCapture(LOCAL_FILE)

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

@app.get("/")
def root():
    return {"status": "running"}

@app.get("/info")
def info():
    return {
        "fps": fps,
        "width": width,
        "height": height,
        "frames": frame_count
    }

@app.get("/frame/{index}")
def get_frame(index: int):
    cap.set(cv2.CAP_PROP_POS_FRAMES, index)
    ret, frame = cap.read()

    if not ret:
        return {"error": "Frame not found"}

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
    raw = frame.flatten().tolist()

    return {"data": raw}