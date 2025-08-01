import os
import shutil
from PyPDF2 import PdfReader

# Keyword-based category mapping
keywords_map = {
    "Invoices": ["invoice", "amount due", "bill"],
    "Resumes": ["resume", "cv", "experience", "skills"],
    "Meetings": ["meeting", "minutes", "agenda", "discussion"]
}

def get_category(content):
    content = content.lower()
    for category, keywords in keywords_map.items():
        if any(keyword in content for keyword in keywords):
            return category
    return "Uncategorized"

def read_txt_content(file_path):
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    except Exception as e:
        print(f"[Text Read Error] {file_path}: {e}")
        return ""

def read_pdf_content(file_path):
    try:
        reader = PdfReader(file_path)
        return " ".join([page.extract_text() or "" for page in reader.pages])
    except Exception as e:
        print(f"[PDF Read Error] {file_path}: {e}")
        return ""

def organize_by_content(folder_path):
    if not os.path.isdir(folder_path):
        print("Folder does not exist.")
        return

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)
        if not os.path.isfile(file_path):
            continue

        content = ""
        ext = file_name.lower().split(".")[-1]

        if ext == "txt":
            content = read_txt_content(file_path)
        elif ext == "pdf":
            content = read_pdf_content(file_path)
        else:
            continue

        category = get_category(content)
        target_path = os.path.join(folder_path, category)
        os.makedirs(target_path, exist_ok=True)

        try:
            shutil.move(file_path, os.path.join(target_path, file_name))
            print(f"Moved '{file_name}' --> '{category}'")
        except Exception as e:
            print(f"[Move Error] {file_name}: {e}")

    print("File organization complete!")

# ✅ CHANGE THIS to your folder path:
organize_by_content("D:/your-folder-name")
