import os
import shutil
import argparse
from datetime import datetime
import json
from pathlib import Path

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".json"],
    "Others": []
}

# EXPAND PATH 
def expand_path(path):
    return Path(os.path.expanduser(path))

# ORGANIZE BY FILE TYPE
def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for category, extensions in FILE_CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"


# ORGANIZE BY DATE
def get_date_folder(filepath):
    ts = os.path.getmtime(filepath)
    dt = datetime.fromtimestamp(ts)
    return dt.strftime("%Y/%m")

# MAIN FUNCTION
def organize_folder(path, apply_changes=False, by_date=False):
    path = expand_path(path)
    report = {"moved": [], "skipped": [], "mode": "by_date" if by_date else "by_type"}

    if not path.exists():
        print("Path does not exist.")
        return report

    for item in path.iterdir():
        if item.is_file():
            if by_date:
                folder = get_date_folder(item)
            else:
                folder = get_category(item.name)

            target_dir = path / folder
            target_dir.mkdir(parents=True, exist_ok=True)

            target_path = target_dir / item.name

            if apply_changes:
                shutil.move(str(item), str(target_path))
                report["moved"].append({"file": item.name, "to": str(target_path)})
            else:
                report["skipped"].append({"file": item.name, "to": str(target_path)})

    return report

def save_reports(report):
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    json_file = f"lazy-organizer-report-{now}.json"
    md_file = f"lazy-organizer-report-{now}.md"

    # Save JSON (UTF-8 safe)
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    # Save Markdown (UTF-8 safe)
    with open(md_file, "w", encoding="utf-8") as f:
        f.write("# Lazy Organizer Report\n\n")
        f.write(f"**Mode:** {report['mode']}\n\n")
        
        f.write("## Moved Files\n")
        for m in report["moved"]:
            f.write(f"- {m['file']} --> {m['to']}\n")  
        
        f.write("\n## Preview (Skipped) Files\n")
        for s in report["skipped"]:
            f.write(f"- {s['file']} --> {s['to']}\n")   

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lazy Organizer Automation Script")
    parser.add_argument("--path", type=str, required=True, help="Folder to organize")
    parser.add_argument("--apply", action="store_true", help="Actually move files")
    parser.add_argument("--bydate", action="store_true", help="Organize by date instead of file type")

    args = parser.parse_args()

    print("Running Lazy Organizer...\n")
    report_data = organize_folder(args.path, args.apply, args.bydate)
    save_reports(report_data)
    print("Completed! Reports saved.")
