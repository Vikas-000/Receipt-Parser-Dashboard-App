import streamlit as st
import cv2
import pytesseract
import numpy as np
import re
from pdf2image import convert_from_bytes

st.title("Receipt Parser")

file = st.file_uploader("Upload Receipt", type=["jpg", "png", "jpeg", "pdf"])

if file:
    file_type = file.type

    # If Image
    if "image" in file_type:
        bytes_data = file.read()
        nparr = np.frombuffer(bytes_data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    #  If PDF
    elif "pdf" in file_type:
        images = convert_from_bytes(file.read())
        img = np.array(images[0])   # first page
        img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Show image
    st.image(img, caption="Processed Image")

    # OCR
    text = pytesseract.image_to_string(img)

    st.text("Extracted Text:")
    st.text(text)

    # Extract total
    match = re.search(r'(?i)total[:\s]*\$?(\d+(?:\.\d{2})?)', text)
    if match:
        st.success(f"Total Amount: ${match.group(1)}")
    else:
        st.warning("Total not found")