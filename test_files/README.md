# File Integrity Checker


## Description
This project monitors files by calculating their SHA-256 hashes and detects any modifications, deletions, or newly added files.

 ## Features
- Scan folders
- Calculate SHA-256 hashes
- Detect modified files
- Detect deleted files
- Detect new files
- Save hashes in a JSON database


## How to Run
1. Clone the repository.

2. Open the project in VS Code.

3. Run:

```bash
py main.py


## Project Structure
```text
File-Integrity-Checker/
│
├── main.py
├── integrity.py
├── database.json
├── README.md
└── test_files/
    ├── report.txt
    └── notes.txt
```


## Example Output
```text
========================================
File Integrity Report
========================================

[OK] report.txt - Unchanged
[WARNING] notes.txt - Modified
[NEW] secret.txt

========================================
Summary
========================================

Unchanged : 1
Modified  : 1
Deleted   : 0
New Files : 1

========================================
Scan Completed
========================================
```
## Screenshots

### Unchanged

![Unchanged](images/unchanged.png)

### Modified

![Modified](images/modified.png)

By : Mjd alturaysi