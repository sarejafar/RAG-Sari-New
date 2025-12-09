import os
from pathlib import Path

# المجلدات
RAW_MARKDOWN = Path("rag_databases/raw_markdown")
CLEAN_MARKDOWN = Path("rag_databases/clean_markdown")

# ملفات RAG المطلوبة
RAG_FILES = [
    "Chunks.csv",
    "Chunks.json",
    "Master_index.json",
    "Metadata.json",
    "Entities.json",
    "Glossary.json",
    "Timeline.json"
]

def check_folder(path):
    if path.exists() and path.is_dir():
        print(f"✅ المجلد موجود: {path}")
    else:
        print(f"❌ المجلد مفقود: {path}")

def check_files(path, extension=None):
    if not path.exists():
        print(f"❌ المسار غير موجود: {path}")
        return []
    files = list(path.glob(f"*{extension}" if extension else "*"))
    if files:
        for f in files:
            print(f"✅ موجود: {f.name}")
    else:
        print(f"❌ لا يوجد ملفات {extension or ''} في: {path}")
    return files

# التحقق من المجلدات
check_folder(RAW_MARKDOWN)
check_folder(CLEAN_MARKDOWN)

print("\n-- التحقق من ملفات ZIP في raw_markdown --")
zip_files = check_files(RAW_MARKDOWN, ".zip")

print("\n-- التحقق من ملفات md داخل raw_markdown --")
md_files_found = []
for item in RAW_MARKDOWN.iterdir():
    if item.is_dir():
        md_files_found.extend(check_files(item, ".md"))
if not md_files_found:
    print("❌ لم يتم العثور على أي ملفات .md داخل مجلدات ZIP المفكوكة")

print("\n-- التحقق من ملفات RAG في clean_markdown --")
for file in RAG_FILES:
    file_path = CLEAN_MARKDOWN / file
    if file_path.exists():
        print(f"✅ موجود: {file}")
    else:
        print(f"❌ مفقود: {file}")

print("\n🎯 التحقق اكتمل")
