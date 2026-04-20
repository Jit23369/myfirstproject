# File Utility CLI

A simple Python command-line tool for managing files with two main features:
- **Get file information**: View detailed details about files/directories
- **Organize files**: Automatically organize files into subdirectories by type or date

## Installation

1. Clone the repository:
```bash
git clone <repo-url>
cd myfirstproject
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies (if any):
```bash
pip install -r requirements.txt
```

## Usage

### Get File Information
Display detailed information about a file or directory:

```bash
python main.py info <filepath>
```

**Example:**
```bash
python main.py info main.py
```

**Output:**
```
File: main.py
Path: /full/path/to/main.py
Size: 2,583 bytes (0.00 MB)
Modified: 2026-04-20 09:37:29
Permissions: 644
Type: File
```

### Organize Files
Automatically organize files in a directory into subfolders:

```bash
python main.py organize <directory> [--by type|date]
```

**Organize by file type (default):**
```bash
python main.py organize ./my_files
```
Creates subfolders: `txt/`, `pdf/`, `jpg/`, etc.

**Organize by date:**
```bash
python main.py organize ./my_files --by date
```
Creates subfolders: `2026-04-20/`, `2026-04-19/`, etc.

## Features

- **File Info**: Size, modification date, permissions, file type
- **File Organization**: Group files by extension or modification date
- **Non-destructive**: Creates new folders, safely moves files

## Requirements

- Python 3.7+
- Standard library only (no external dependencies)

## License

MIT
