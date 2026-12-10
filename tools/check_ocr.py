import os

# Check if pytesseract or easyocr is installed
for pkg in ['pytesseract', 'easyocr', 'cv2']:
    try:
        __import__(pkg)
        print(f"{pkg}: available")
    except ImportError:
        print(f"{pkg}: NOT available")
