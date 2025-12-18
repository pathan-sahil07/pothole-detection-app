import cv2

# Function from your app
def detect_potholes(frame):
    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

# Read image from file
input_path = "input.jpg"   # replace with your image path
output_path = "output.jpg"

# Open image (OpenCV reads in BGR)
frame_bgr = cv2.imread(input_path)
# Convert BGR to RGB
frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)

# Process image
result = detect_potholes(frame_rgb)

# Convert result back to BGR for saving
result_bgr = cv2.cvtColor(result, cv2.COLOR_RGB2BGR)
cv2.imwrite(output_path, result_bgr)

print(f"Processed image saved to {output_path}")

