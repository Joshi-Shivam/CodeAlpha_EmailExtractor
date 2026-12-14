# CodeAlpha - Automated Email Extractor

A Python task-automation script built as **Task 3** of the **CodeAlpha Python Programming Internship**. It scans unstructured `.txt` files using regular expressions, extracts all valid email addresses, removes case-insensitive duplicates, and saves the cleaned list to `extracted_emails.txt`.

---

## Features

- **Flexible Input File Selection:** Prompts for a target `.txt` file and defaults automatically to `input.txt` when left blank.
- **Regex Pattern Matching:** Accurately identifies standard email formats embedded anywhere inside unstructured text.
- **Case-Insensitive Deduplication:** Normalizes addresses to lowercase and filters out duplicate entries while preserving order.
- **Automated File Export:** Writes the final unique email list line-by-line into `extracted_emails.txt`.
- **Safe File Handling:** Verifies file existence with `os.path.exists()` before reading to prevent runtime crashes.

---

## Concepts & Modules Used

- **Language:** Python 3
- **`re` Module:** Regular expression matching via `re.findall()`
- **`os` Module:** File path verification via `os.path.exists()`
- **File I/O:** UTF-8 text reading and writing with `with open()`
- **Data Processing:** List deduplication and string normalization

---

## Project Structure

    CodeAlpha_EmailExtractor/
    ├── main.py                # Automated email extraction script
    ├── input.txt              # Sample unstructured input text
    ├── extracted_emails.txt   # Generated output with unique emails
    └── README.md              # Project documentation

---

## How to Run

1. **Clone the repository:**
   `git clone https://github.com/Joshi-Shivam/CodeAlpha_EmailExtractor.git`

2. **Navigate to the project directory:**
   `cd CodeAlpha_EmailExtractor`

3. **Run the script:**
   `python main.py`

---

## Sample Output

### Console Session

    === Automated Email Extractor ===
    Enter source file name (default: input.txt): input.txt

    Found 4 unique email(s):
      - hr@codealpha.tech
      - support.team@gmail.com
      - dev_lead@techhub.in
      - partnerships@cloudscale.org

    Saved to 'extracted_emails.txt'!

### Generated `extracted_emails.txt`

    hr@codealpha.tech
    support.team@gmail.com
    dev_lead@techhub.in
    partnerships@cloudscale.org
