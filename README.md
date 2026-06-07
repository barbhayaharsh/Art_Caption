# Art Art Caption Generator

An AI-powered web application that generates **art captions** from uploaded images using a fine-tuned vision-language model.

---

## Live Demo

 https://piyushmodi1128-art-caption-generator.hf.space

---

## Project Overview

This project uses a fine-tuned **BLIP (Bootstrapped Language Image Pretraining)** model to generate visually appealing and aesthetic captions for any input image.

---

## Features

* Upload any image
* Generate aesthetic captions instantly
* Fast inference using optimized model loading
* Deployed on Hugging Face Spaces

---

## Tech Stack

* **Frontend/UI**: Gradio
* **Backend/Model**: Python, PyTorch
* **Model**: BLIP (Fine-tuned)
* **Deployment**: Hugging Face Spaces
* **Storage**: Google Drive (for model hosting)

---

## DataSet Link

* "https://www.kaggle.com/datasets/adarsh2626/old-art-style-images-with-captions-dataset"

---

## How It Works

1. User uploads an image
2. Image is processed using BLIP processor
3. Fine-tuned model generates caption
4. Caption is displayed in UI

---

## Project Structure

```
├── app.py 
├── model_download.py            
├── requirements.txt    
├── README.md  
├── .gitignore         
```

---

## Model Details

* Model is **fine-tuned on aesthetic caption dataset**
* Hosted externally on **Google Drive**
* Automatically downloaded during first run

---

## Note

* First run may take time due to model download (~1GB)
* Ensure stable internet connection

---

## Author

**Piyush Kumar Sahu**
B.Tech AI Student

---

