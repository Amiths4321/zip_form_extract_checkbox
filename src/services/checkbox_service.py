import cv2

def detect_checkbox(image_path):
    img = cv2.imread(image_path, 0)
    _, thresh = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY_INV)

    white_pixels = cv2.countNonZero(thresh)

    return "checked" if white_pixels > 5000 else "unchecked"