import os
import sys

TEXT = "At midnight the fridge light catches me holding a pickle like a crystal ball waiting for it to confirm my choices are fermented not rotten."

def main():
    content = TEXT + "\n"
    if not (1 <= len(content) <= 280 and content.strip()):
        raise ValueError("content validation failed")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    out_path = out_dir + os.sep + "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
