import cv2
import numpy as np

# Load the image of the book page
image = cv2.imread('pocs\opencv_image_extractor\page_1.png')
# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# Apply a binary threshold to create a black and white image
_, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

# Find contours
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# Filter contours by area and approximate them to smooth the polygon
min_area = 5000  # Adjust this minimum area to your needs
image_counter = 0

for contour in contours:
    area = cv2.contourArea(contour)
    if area > min_area:
        # Get the bounding rectangle for the contour
        x, y, w, h = cv2.boundingRect(contour)
        # Extract the Region of Interest (ROI)
        roi = image[y:y+h, x:x+w]
        # Save the extracted image
        cv2.imwrite(f"extracted_image_{image_counter}.png", roi)
        image_counter += 1