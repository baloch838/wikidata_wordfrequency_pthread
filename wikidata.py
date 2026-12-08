"""
Download enwik8 and split it into train / valid / test text files.

Usage:  python3 prepare_data.py [output_dir]      (default output_dir = data)

Creates:
  data/train.txt   first 90,000,000 bytes   (main benchmark file)
  data/valid.txt   next   5,000,000 bytes   (for checking correctness)
  data/test.txt    last   5,000,000 bytes   (small file for quick debugging)
"""
import os
import sys
import urllib.request
import zipfile

URL = "http://mattmahoney.net/dc/enwik8.zip"
out_dir = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "data")
os.makedirs(out_dir, exist_ok=True)

raw_path = os.path.join(out_dir, "enwik8")

# 1. Download and extract (skipped if already present)
if not os.path.exists(raw_path):
    zip_path = raw_path + ".zip"
    print("Downloading", URL, "...")
    urllib.request.urlretrieve(URL, zip_path)
    print("Extracting ...")
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(out_dir)
    os.remove(zip_path)

# 2. Read as bytes (avoids UTF-8 decoding problems) and split
with open(raw_path, "rb") as f:
    data = f.read()
print("enwik8 size: %d bytes" % len(data))

splits = {
    "train.txt": data[:90_000_000],
    "valid.txt": data[90_000_000:95_000_000],
    "test.txt":  data[95_000_000:100_000_000],
}

# 3. Write the split files
for name, chunk in splits.items():
    path = os.path.join(out_dir, name)
    with open(path, "wb") as f:
        f.write(chunk)
    print("Wrote %-20s %d bytes" % (path, len(chunk)))