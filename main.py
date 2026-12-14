import os
import re

def extract_emails():
    print("=== Automated Email Extractor ===")
    source_file = input("Enter source file name (default: input.txt): ").strip()
    if not source_file:
        source_file = "input.txt"

    if not os.path.exists(source_file):
        print(f"File '{source_file}' not found.")
        return

    with open(source_file, "r", encoding="utf-8") as file:
        content = file.read()

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    found_emails = re.findall(pattern, content)

    unique_emails = []
    for email in found_emails:
        lower_email = email.lower()
        if lower_email not in unique_emails:
            unique_emails.append(lower_email)

    if not unique_emails:
        print("No email addresses found.")
        return

    output_file = "extracted_emails.txt"
    with open(output_file, "w", encoding="utf-8") as file:
        for email in unique_emails:
            file.write(email + "\n")

    print(f"\nFound {len(unique_emails)} unique email(s):")
    for email in unique_emails:
        print(f"  - {email}")

    print(f"\nSaved to '{output_file}'!")
if __name__ == "__main__":
    extract_emails()