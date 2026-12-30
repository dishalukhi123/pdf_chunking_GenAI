# PDF Text Extraction & Chunking App

A beginner-friendly Streamlit application that extracts text from PDF files and divides it into word-based chunks with overlap.

## Features

- Upload a PDF file
- Extract text page by page using PyPDF
- View the combined extracted text
- Configure chunk size and overlap
- View generated chunks
- Download extracted text as TXT
- Download chunk records as JSON
- View page-by-page character counts

## Project structure

```text
pdf_chunking_streamlit/
├── app.py
├── requirements.txt
└── README.md
```

## Setup on Windows (PowerShell)

Open the project folder in VS Code.

### 1. Create a virtual environment

```powershell
py -m venv .venv
```

### 2. Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use this command for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install packages

```powershell
pip install -r requirements.txt
```

### 4. Run the Streamlit app

```powershell
streamlit run app.py
```

The app will open in your browser.

## Chunking example

Default settings:

- Chunk size: 250 words
- Overlap: 50 words

The overlap repeats some words from the end of one chunk at the beginning of the next chunk. This helps preserve context between chunks.

## Note

PyPDF extracts selectable text. If a PDF contains only scanned page images, OCR (Optical Character Recognition) is required to extract its text.
