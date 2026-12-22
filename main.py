import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asset.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")


def main():
    try:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(SRC, "rb") as f:
            data = f.read()
        with open(OUT, "wb") as f:
            f.write(data)
        os.chmod(OUT, 0o644)
        print("wrote entry.png bytes:", len(data))
    except Exception as e:
        print("fallback:", e)
        try:
            shutil.copyfile(SRC, OUT)
            os.chmod(OUT, 0o644)
        except Exception as e2:
            print("copy failed:", e2)


if __name__ == "__main__":
    main()
