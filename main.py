from pathlib import Path

review = "Two stars: late dinner, shut doors, warm laptop; my 3am laps on her bladder are the only room-service bell."
Path("/output/entry.txt").write_bytes(review.encode("utf-8"))
