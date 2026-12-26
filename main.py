import os

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.png")
with open(src, "rb") as f:
    data = f.read()
with open(dest, "wb") as f:
    f.write(data)
