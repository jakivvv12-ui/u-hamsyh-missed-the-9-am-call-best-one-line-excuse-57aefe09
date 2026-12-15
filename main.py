import os

TEXT = "My dog presented me a dead mouse at 8:58; I had to hold a small ceremony."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
