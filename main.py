"""I Was Never Near the Plant.

Writes the entry picture (entry.jpg, 1024x1024 JPEG) to /output/entry.png
for the make.fun judged-artifact harness. Falls back to ./output/entry.png
when /output is not writable (local runs).

The picture: a tabby cat sits proudly upright, chest out and chin up,
beside a freshly tipped-over terracotta flowerpot with spilled soil,
wearing its most innocent offended face and looking away from the mess.
One core gag only: on the sunlit wall behind it, the cat's big crisp
shadow betrays it — the shadow cat stretches out one front paw, pushing
the flowerpot over, mid-crime. Real cat innocent, shadow guilty.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")


def main() -> None:
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, "entry.png")
            shutil.copyfile(SRC, dst)
            print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.png")


if __name__ == "__main__":
    main()
