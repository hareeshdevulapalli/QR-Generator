# Biox Systems — QR Code Generator

**Course:** Secure Software Development  
**Assignment:** 2  
**Organization:** Biox Systems  
**Example URL:** [University of the Cumberlands online programs](https://degrees.ucumberlands.edu/)  

Console application that encodes a web address into a scannable PNG quick-response (QR) image. QR codes were created in 1994 by Denso Wave (Japan) as a two-dimensional, machine-readable way to store text such as URLs.

---

## Project files

| File | Purpose |
|------|---------|
| `biox_qr_generator.py` | Main Python program |
| `requirements.txt` | Dependency manifest for `pip` |
| `biox_systems_qr.png` | Sample output image (created after you run the app) |
| `Assignment_2_Report.docx` | APA 7th edition submission report with figures |
| `README.md` | Setup and usage instructions |

---

## Environment

- Python 3.9+
- Visual Studio Code (recommended)
- GitHub account (repository link for submission)

---

## Install dependencies

```bash
cd Assignment_2
python3 -m venv .venv
source .venv/bin/activate          # macOS/Linux
# .venv\Scripts\activate           # Windows
pip install -r requirements.txt
```

---

## Run the application

```bash
python biox_qr_generator.py
```

1. Enter a web address (example: `https://degrees.ucumberlands.edu/` or `degrees.ucumberlands.edu`).
2. Press **Enter** to save `biox_systems_qr.png`, or type another filename.
3. Open the PNG and scan it with a phone to confirm the link opens.

Type `quit` at the prompt to exit without generating an image.

---

## Program structure

| Function | Role |
|----------|------|
| `format_web_address()` | Adds `https://` when the user omits a protocol |
| `link_passes_check()` | Validates that the input has a host name |
| `create_scannable_png()` | Builds and saves the QR image |
| `start_biox_session()` | Interactive console workflow |

---

## Submission checklist

- [ ] `biox_qr_generator.py` pushed to GitHub  
- [ ] `requirements.txt` included in the repository  
- [ ] `Assignment_2_Report.docx` updated with your name and GitHub URL  
- [ ] Terminal screenshot and QR image pasted into the Word report (if not already embedded)  

---

## GitHub (example)

```bash
git init
git add biox_qr_generator.py requirements.txt README.md .gitignore
git commit -m "Biox Systems QR generator — Assignment 2"
git remote add origin https://github.com/YOUR_USERNAME/biox-qr-generator.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub account and add that URL to `Assignment_2_Report.docx`.

### Regenerate the Word report

After you run the app (so `biox_systems_qr.png` exists):

```bash
python build_report_docx.py
```

This refreshes `Assignment_2_Report.docx` (APA 7 student paper format) with the latest QR image embedded.
