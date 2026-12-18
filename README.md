# Receipt Parser Dashboard App

A Python-based receipt parsing application built using Streamlit, OpenCV and Tesseract OCR. The application allows users to upload receipt images or PDF documents, process them, extract text using Optical Character Recognition (OCR), and identify the total amount using Regular Expressions.

## Features

- **Receipt Upload:** Upload receipt files in JPG, JPEG, PNG and PDF formats.
- **Image Processing:** Convert receipt images into grayscale using OpenCV.
- **OCR Text Extraction:** Extract text from receipts using Pytesseract.
- **PDF Support:** Convert PDF pages into images for text extraction.
- **Total Amount Detection:** Identify the total amount from extracted receipt text using Regular Expressions.
- **Extracted Text Display:** View the processed receipt image and extracted text through the Streamlit interface.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| OpenCV | Image processing |
| Tesseract OCR | Text extraction |
| Pytesseract | Python integration for Tesseract OCR |
| NumPy | Image array processing |
| Regular Expressions | Total amount extraction |
| pdf2image | PDF to image conversion |

## Project Structure

```text
Receipt-Parser-Dashboard-App/
│
├── Project.py
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Vikas-000/Receipt-Parser-Dashboard-App.git
```

### 2. Navigate to the Project Directory

```bash
cd Receipt-Parser-Dashboard-App
```

### 3. Install Python Dependencies

```bash
pip install streamlit opencv-python pytesseract numpy pdf2image
```

### 4. Install Required System Dependencies

- Install **Tesseract OCR** on your system.
- Install **Poppler** for PDF processing through pdf2image.
- Ensure the required executables are accessible through your system PATH.

### 5. Run the Application

```bash
streamlit run Project.py
```

The application will open in your default web browser.

## How It Works

1. Upload a receipt image or PDF document.
2. The application processes the uploaded file.
3. OpenCV converts the receipt image into grayscale.
4. Tesseract OCR extracts text from the processed image.
5. Regular Expressions search for the total amount.
6. The extracted text and detected total amount are displayed on the dashboard.

## Future Improvements

- Improve receipt information extraction.
- Extract merchant name, date and individual item details.
- Support multi-page PDF processing.
- Improve total amount detection for different receipt formats.
- Add receipt data storage and download functionality.

## Author

**Vikas V M**

GitHub: [Vikas-000](https://github.com/Vikas-000)

---

If you find this project useful, feel free to explore the repository and share your feedback!
