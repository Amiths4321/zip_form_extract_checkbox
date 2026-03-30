import pytesseract
import cv2

def extract_text(image_path):
    img = cv2.imread(image_path)
    return pytesseract.image_to_string(img)