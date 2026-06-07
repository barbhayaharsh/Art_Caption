from transformers import BlipProcessor, BlipForConditionalGeneration
import gdown
import zipfile
import os 

def setup_model():
    if not os.path.exists("my_model"):
        file_id = "1j88JRaibRDvdx4izqq70IDNf9EsORdwp"
        url = f"https://drive.google.com/uc?id={file_id}"

        gdown.download(url, "model.zip", quiet=False, fuzzy=True)

        os.makedirs("my_model", exist_ok=True)

        with zipfile.ZipFile("model.zip", 'r') as zip_ref:
            zip_ref.extractall("my_model")

        os.remove("model.zip")

    from transformers import BlipProcessor, BlipForConditionalGeneration

    processor = BlipProcessor.from_pretrained("my_model")
    model = BlipForConditionalGeneration.from_pretrained("my_model")

    return processor, model