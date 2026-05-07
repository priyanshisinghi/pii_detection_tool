import re

def load_file(filename):
    with open(filename, "r") as f:
        return f.read()

patterns = {
    "Email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "Phone": r"\b[6-9]\d{9}\b",
    "Aadhaar": r"\b\d{4}\s\d{4}\s\d{4}\b",
    "PAN": r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
    "Credit Card": r"\b(?:\d{4}\s){3}\d{4}\b"
}


def detect_pii(text):
    results = {}
    for key, pattern in patterns.items():
        results[key] = re.findall(pattern, text)
    return results

def save_report(results):
    with open("report.txt", "w") as r:
        r.write("PII Detection Report\n")
        r.write("====================\n\n")
        for key, values in results.items():
            r.write(f"{key}:\n")
            if values:
                for item in values:
                    r.write(f"  - {item}\n")
            else:
                r.write("  No instances found.\n")
            r.write("\n")

if __name__ == "__main__":
    text = load_file("sample_data.txt")
    results = detect_pii(text)
    save_report(results)
    print("Scan complete! Check report.txt for results.")
