import json
from pathlib import Path

import streamlit as st
from pypdf import PdfReader


def extract_pdf_pages(pdf_file):
    """Extract text from each PDF page."""
    reader = PdfReader(pdf_file)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""
        if page_text.strip():
            pages.append({
                "page": page_number,
                "text": page_text.strip()
            })

    return pages


def combine_pages_with_markers(pages):
    """Combine page text and keep page-number markers."""
    return "\n\n".join(
        f"[Page {page['page']}]\n{page['text']}"
        for page in pages
    )


def extract_full_text(pages):
    """Combine all extracted page text."""
    return "\n\n".join(page["text"] for page in pages)


def chunk_text(text, chunk_size=250, overlap=50):
    """Split text into word-based chunks with overlap."""
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")
    if overlap < 0:
        raise ValueError("Overlap cannot be negative.")
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    words = text.split()
    chunks = []
    start = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def build_chunk_records(pdf_name, text, chunk_size, overlap):
    """Create records with ID, text, and PDF source."""
    chunks = chunk_text(text, chunk_size, overlap)

    return [
        {
            "id": chunk_id,
            "text": chunk,
            "source": pdf_name
        }
        for chunk_id, chunk in enumerate(chunks, start=1)
    ]


st.set_page_config(
    page_title="PDF Text Extractor & Chunking",
    page_icon="📄",
    layout="wide"
)

st.title("📄 PDF Text Extraction & Chunking")
st.write(
    "Upload a PDF, extract its text page by page, and split it into "
    "overlapping word-based chunks."
)

with st.sidebar:
    st.header("Chunk Settings")
    chunk_size = st.number_input(
        "Chunk size (words)",
        min_value=1,
        max_value=5000,
        value=250,
        step=10
    )
    overlap = st.number_input(
        "Overlap (words)",
        min_value=0,
        max_value=4999,
        value=50,
        step=5
    )
    st.caption("Overlap must be smaller than the chunk size.")

uploaded_file = st.file_uploader("Upload your PDF file", type=["pdf"])

if uploaded_file is not None:
    if overlap >= chunk_size:
        st.error("Please set overlap smaller than chunk size.")
        st.stop()

    try:
        pages = extract_pdf_pages(uploaded_file)
        full_text = extract_full_text(pages)

        if not pages or not full_text.strip():
            st.warning(
                "No selectable text was found. This PDF may contain scanned "
                "images. OCR is needed for scanned PDFs."
            )
            st.stop()

        records = build_chunk_records(
            uploaded_file.name,
            full_text,
            int(chunk_size),
            int(overlap)
        )

        st.success("PDF processed successfully!")

        col1, col2, col3 = st.columns(3)
        col1.metric("Pages with text", len(pages))
        col2.metric("Extracted characters", f"{len(full_text):,}")
        col3.metric("Chunks created", len(records))

        tab1, tab2, tab3 = st.tabs(
            ["📑 Extracted Text", "🧩 Chunks", "📊 Page Details"]
        )

        with tab1:
            st.subheader("Combined PDF Text")
            st.text_area(
                "Extracted content",
                full_text,
                height=350
            )
            st.download_button(
                "Download extracted text",
                data=full_text,
                file_name=f"{Path(uploaded_file.name).stem}_extracted.txt",
                mime="text/plain"
            )

        with tab2:
            st.subheader("Generated Chunks")
            st.caption(
                f"Chunk size: {chunk_size} words | Overlap: {overlap} words"
            )

            for record in records:
                with st.expander(
                    f"Chunk {record['id']} — "
                    f"{len(record['text'].split())} words"
                ):
                    st.write("**Source:**", record["source"])
                    st.write(record["text"])

            json_data = json.dumps(
                records,
                indent=4,
                ensure_ascii=False
            )
            st.download_button(
                "Download chunks as JSON",
                data=json_data,
                file_name="chunks.json",
                mime="application/json"
            )

        with tab3:
            st.subheader("Page-by-page Details")
            for page in pages:
                st.write(
                    f"**Page {page['page']}** — "
                    f"{len(page['text'])} characters"
                )

    except Exception as error:
        st.error(f"Could not process this PDF: {error}")
else:
    st.info("Upload a PDF file to start extracting and chunking text.")

st.divider()
st.caption("PDF Text Extraction & Chunking | Built with Streamlit and PyPDF")
