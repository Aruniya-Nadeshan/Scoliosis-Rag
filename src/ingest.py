# src/ingest.py
import os
import json
import pdfplumber

RAW_DIR = "data/raw"
OUTPUT_PATH = "data/processed/chunks.json"

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def chunk_text(text, target_words=350, overlap_words=50):
    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
    chunks = []
    current_chunk = []
    current_word_count = 0

    for para in paragraphs:
        para_word_count = len(para.split())
        if current_word_count + para_word_count > target_words and current_chunk:
            chunks.append(" ".join(current_chunk))
            overlap_text = " ".join(current_chunk)[-overlap_words:]
            current_chunk = [overlap_text, para]
            current_word_count = len(overlap_text.split()) + para_word_count
        else:
            current_chunk.append(para)
            current_word_count += para_word_count

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks

def process_all_pdfs():
    all_chunks = []
    for topic in os.listdir(RAW_DIR):
        topic_path = os.path.join(RAW_DIR, topic)
        if not os.path.isdir(topic_path):
            continue
        for filename in os.listdir(topic_path):
            if not filename.lower().endswith(".pdf"):
                continue
            pdf_path = os.path.join(topic_path, filename)
            print(f"Processing {pdf_path}...")
            text = extract_text_from_pdf(pdf_path)
            chunks = chunk_text(text)
            for i, chunk in enumerate(chunks):
                all_chunks.append({
                    "id": f"{filename}_{i}",
                    "text": chunk,
                    "topic": topic,
                    "source_file": filename
                })

    os.makedirs("data/processed", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(all_chunks)} chunks to {OUTPUT_PATH}")

if __name__ == "__main__":
    process_all_pdfs()