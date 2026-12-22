"""Generates the winning Christmas tree complaint entry for make.fun."""

import os

ENTRY_TEXT = "I spent four weeks holding your stupid heavy angel, only to be dragged straight to the curb while still digesting the ham."

def main():
    output_dir = "/output"
    fallback_dir = os.path.dirname(os.path.abspath(__file__))
    
    target_path = os.path.join(output_dir, "entry.txt")
    
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {target_path}")
    except OSError:
        fallback_path = os.path.join(fallback_dir, "entry.txt")
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")

if __name__ == "__main__":
    main()
