# Real-Time Footfall Counting System (YOLOv8 + ByteTrack)

## Overview

This project implements a real-time people detection, tracking, and footfall counting system using YOLOv8 and OpenCV.

Each person is assigned a unique ID using ByteTrack-based tracking, ensuring accurate counting without double counting.

## Features

- Real-time person detection
- ID-based multi-object tracking
- Line-crossing footfall counting
- Stable counts (no overcounting)
- Works on video streams

## Tech Stack

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- ByteTrack (via YOLOv8 tracking)

## How It Works

1. Detects people in each frame
2. Tracks individuals across frames with unique IDs
3. Counts a person once when they cross a predefined line

## Use Cases

- Retail footfall analytics
- Gym entry counting
- Office attendance monitoring
- Event crowd analysis

## Run Instructions

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python detect.py
