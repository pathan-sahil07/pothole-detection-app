import gradio as gr
import cv2

def detect_potholes(frame):
    # Convert to BGR for OpenCV
    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

demo = gr.Interface(
    fn=detect_potholes,
    inputs=gr.Video(source="webcam"),  # specify webcam for live feed
    outputs=gr.Video(),
    live=True
)

demo.launch(share=True)
