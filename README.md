# 🗂️ Auto File Organizer v2 (Content-Aware AI Logic)

This Python tool automatically organizes files from a source folder into categorized subfolders **based on their content**.  
It uses keyword detection and PDF text extraction (via PyPDF2) to smartly identify file types — mimicking an AI-powered assistant!

---

## ✨ Features

✅ Automatically scans all files in a folder  
✅ Extracts content (including PDF text)  
✅ Categorizes files into:
- **Invoices**
- **Resumes**
- **Reports**
- **Images**
- **Others**

✅ Creates subfolders automatically  
✅ Handles errors gracefully  
✅ Logically structured and clean Python code

---

## 🔧 Technologies Used

- Python 3.x
- `os`, `shutil` (file handling)
- `PyPDF2` (PDF parsing)
- `re` (regular expressions)
- `chardet` (encoding detection)

---

## 🚀 How to Use

1. Install required package:
   ```bash
   pip install PyPDF2 chardet
