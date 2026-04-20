import argparse
import os
import shutil
from pathlib import Path
from datetime import datetime

def get_file_info(filepath):
    """Get detailed file information."""
    path = Path(filepath)
    if not path.exists():
        print(f"Error: {filepath} does not exist")
        return

    stat = path.stat()
    size_mb = stat.st_size / (1024 * 1024)
    mod_time = datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')

    print(f"\nFile: {path.name}")
    print(f"Path: {path.absolute()}")
    print(f"Size: {stat.st_size:,} bytes ({size_mb:.2f} MB)")
    print(f"Modified: {mod_time}")
    print(f"Permissions: {oct(stat.st_mode)[-3:]}")
    print(f"Type: {'Directory' if path.is_dir() else 'File'}\n")

def organize_files(directory, organize_by="type"):
    """Organize files into subdirectories by type or date."""
    path = Path(directory)
    if not path.exists():
        print(f"Error: {directory} does not exist")
        return

    if not path.is_dir():
        print(f"Error: {directory} is not a directory")
        return

    for item in path.iterdir():
        if item.is_file():
            if organize_by == "type":
                ext = item.suffix[1:] if item.suffix else "no_extension"
                folder = path / ext
            elif organize_by == "date":
                mod_time = datetime.fromtimestamp(item.stat().st_mtime)
                folder = path / mod_time.strftime('%Y-%m-%d')

            folder.mkdir(exist_ok=True)
            new_path = folder / item.name
            shutil.move(str(item), str(new_path))
            print(f"Moved: {item.name} → {folder.name}/")

    print(f"\nFiles organized by {organize_by}!")

def main():
    parser = argparse.ArgumentParser(description="File Utility CLI Tool")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Info command
    info_parser = subparsers.add_parser("info", help="Get file information")
    info_parser.add_argument("filepath", help="Path to file or directory")

    # Organize command
    org_parser = subparsers.add_parser("organize", help="Organize files")
    org_parser.add_argument("directory", help="Directory to organize")
    org_parser.add_argument("--by", choices=["type", "date"], default="type",
                          help="Organize by file type or date")

    args = parser.parse_args()

    if args.command == "info":
        get_file_info(args.filepath)
    elif args.command == "organize":
        organize_files(args.directory, args.by)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
