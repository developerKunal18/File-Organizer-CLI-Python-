import os
import shutil
from pathlib import Path

# Define categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".md", ".pptx", ".xlsx"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".cpp", ".java", ".go"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Media": [".mp3", ".wav", ".mp4", ".mkv", ".mov"],
    "Other": []
}

def organize(path="."):
    path = Path(path)

    if not path.exists():
        print(f"❌ Path not found: {path}")
        return

    for file in path.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            moved = False

            for category, extensions in FILE_TYPES.items():
                if ext in extensions:
                    move_to = path / category
                    move_to.mkdir(exist_ok=True)
                    shutil.move(str(file), str(move_to / file.name))
                    print(f"➡ Moved {file.name} → {category}")
                    moved = True
                    break

            if not moved:
                other = path / "Other"
                other.mkdir(exist_ok=True)
                shutil.move(str(file), str(other / file.name))
                print(f"➡ Moved {file.name} → Other")

    print("\n✨ Done organizing!")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Organize files in a directory by type")
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Folder to organize (default: current folder)"
    )
    args = parser.parse_args()
    organize(args.path)
