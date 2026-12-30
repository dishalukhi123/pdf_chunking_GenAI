# PDF Text Extraction & Chunking App

A beginner-friendly Streamlit application that extracts text from PDF files and divides it into smaller word-based chunks with overlap.



> **Project Explanation Video:**  
> [Click here to watch the complete project explanation](https://drive.google.com/file/d/1Clz8MVQdpn1fRUCMbVQqJgdKkRqU1Uz8/view?usp=sharing)


## Features

- Upload a PDF file.
- Extract text page by page using PyPDF.
- View combined extracted text.
- Configure chunk size and overlap.
- View generated text chunks.
- Download extracted text as TXT.
- Download chunk records as JSON.
- View page-by-page character counts.

## Technologies Used

- Python
- Streamlit
- PyPDF

## Project Structure

```text
pdf_chunking_streamlit/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd pdf_chunking_streamlit
```

### 3. Create a virtual environment

```bash
py -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Install required libraries

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Chunking Example

Default settings:

- Chunk Size: 250 words
- Overlap: 50 words

**What is overlap?**

Overlap means repeating some words from the previous chunk in the next chunk. It helps maintain context between chunks.

## How It Works

1. Upload a PDF document.
2. Extract text from each PDF page.
3. Combine all extracted text.
4. Divide the text into smaller chunks.
5. Display the generated chunks.
6. Download the extracted text or chunk records.

## Important Note

PyPDF extracts selectable text from PDF documents. If your PDF contains scanned images instead of selectable text, OCR (Optical Character Recognition) is required.

## Author

Created as a beginner-friendly Python and Streamlit project.