"""
main.py - Entry point for the make.fun contest 'Your Houseplant Writes Your Performance Review'.
"""

from pathlib import Path

def main():
    # The exact houseplant performance review entry line
    entry_line = "Meets expectations: waters me when I droop, rotates me for light, and has kept my one yellow leaf on a performance improvement plan since March."
    
    # Use absolute path /output/entry.txt as required by the contest harness
    output_path = Path("/output/entry.txt")
    
    # Ensure the parent directory exists
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write exactly the entry line as UTF-8 without extra trailing newlines
    output_path.write_text(entry_line, encoding="utf-8")

if __name__ == "__main__":
    main()
