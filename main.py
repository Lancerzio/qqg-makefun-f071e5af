from pathlib import Path

review = "Two stars: late dinner, shut doors, warm laptop; at 3am I run laps on her bladder until room service picks up."
Path("/output/entry.txt").write_text(review, encoding="utf-8")
