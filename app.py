import gradio as gr
from PIL import Image
import os
from model_download import setup_model

processor, model = setup_model()

def generate_caption(image):
    inputs = processor(image, return_tensors="pt")
    out = model.generate(**inputs)
    caption = processor.decode(out[0], skip_special_tokens=True)
    return caption

interface = gr.Interface(
    fn=generate_caption,
    inputs=gr.Image(type="pil"),
    outputs="text",
    title="Art Caption Generator",
    description="Upload an image and get an aesthetic caption"
)

interface.launch()