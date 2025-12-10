# File Merger GUI

## Overview
File Merger GUI is a simple Python desktop application that allows users to merge multiple files into a single output file.  
The files are combined **exactly in the order you choose**, with no processing or modification of their contents.

This tool is ideal for:
- Merging multiple Python (`.py`) files into one
- Combining text files for documentation or review
- Quickly assembling large codebases into a single file

---

## Features
- Graphical User Interface (GUI)
- Add multiple files at once
- Drag-free ordering using **Move Up / Move Down**
- Remove selected files or clear the entire list
- Supports `.py`, `.txt`, and all text-based files
- Optional file headers added between merged files
- No programming knowledge required for use

---

## Requirements
- Python 3.7 or newer
- Tkinter (comes pre-installed with most Python distributions)

---

## Installation
No additional installation is needed.

1. Save the file:
   ```
   file_merger_gui.py
   ```

2. Make sure Python is installed:
   ```
   python --version
   ```

---

## How to Run
Open a terminal in the directory containing the file and run:

```bash
python file_merger_gui.py
```

The GUI window will open automatically.

---

## How to Use

### 1. Add Files
- Click **Add Files**
- Select one or multiple files
- Files will appear in the list box

### 2. Set File Order
- Select a file in the list
- Use **Move Up** and **Move Down** buttons
- The displayed order is the merge order

### 3. Remove or Clear Files
- **Remove Selected** removes one file
- **Clear All** removes everything

### 4. Merge Files
- Click **Merge & Save**
- Choose output filename and format
- The merged file will be saved to your chosen location

---

## Output Format
The output file contains all directory-selected files concatenated in sequence.
Each file is preceded by a marker for clarity:

```text
# ===== FILE 1: example.py =====
```

This can be removed easily if needed.

---

## Supported File Types
- Python files (`.py`)
- Text files (`.txt`)
- Any UTF-8 compatible text file

---

## Error Handling
- Duplicate file selection is prevented
- Empty merges are blocked
- Encoding issues are handled safely using fallback replacement

---

## Limitations
- Binary files are not supported
- Files are merged sequentially only (no interleaving)

---

## License
Free to use for educational, academic, and personal projects.

---

## Author
Created for quick and reliable file merging with manual control over file order.
