import os
import json
import csv
from pathlib import Path

# المجلدات
RAW_MARKDOWN = Path("rag_databases/raw_markdown")
CLEAN_MARKDOWN = Path("rag_databases/clean_markdown")

# إنشاء مجلد clean_markdown إذا لم يكن موجوداً
CLEAN_MARKDOWN.mkdir(parents=True, exist_ok=True)

# قوائم لتخزين البيانات المشتقة
chunks = []
metadata = []
master_index = []
entities = []
glossary = []
timeline = []

def process_md_file(md_path, source_zip):
    """اقرأ ملف md وأنتج بيانات وهمية لكل قاعدة (كمثال)"""
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Chunk لكل ملف
    chunks.append({"source": str(md_path), "content": content[:500]})  # مثال 500 حرف
    metadata.append({"source": str(md_path), "length": len(content)})
    master_index.append({"source": str(md_path), "title": md_path.stem})
    entities.append({"entities": [], "source": str(md_path)})
    glossary.append({"terms": [], "source": str(md_path)})
    timeline.append({"events": [], "source": str(md_path)})

# البحث عن جميع ملفات md داخل مجلدات raw_markdown
for zip_folder in RAW_MARKDOWN.iterdir():
    if zip_folder.is_dir():
        for root, dirs, files in os.walk(zip_folder):
            for file in files:
                if file.lower().endswith(".md"):
                    md_file_path = Path(root) / file
                    process_md_file(md_file_path, zip_folder.name)

# حفظ الملفات المشتقة بصيغة JSON و CSV
def save_json(data, filename):
    with open(CLEAN_MARKDOWN / filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def save_csv(data, filename):
    if not data:
        return
    keys = data[0].keys()
    with open(CLEAN_MARKDOWN / filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

# حفظ كل الملفات
save_csv(chunks, "Chunks.csv")
save_json(chunks, "Chunks.json")
save_json(metadata, "Metadata.json")
save_json(master_index, "Master_index.json")
save_json(entities, "Entities.json")
save_json(glossary, "Glossary.json")
save_json(timeline, "Timeline.json")

print("✅ ملفات RAG المشتقة تم إنشاؤها في rag_databases/clean_markdown/")
