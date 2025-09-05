import os
import tempfile
from fastapi import FastAPI, File, UploadFile
import whisper
from googletrans import Translator

app = FastAPI(title="VK Teams - Voice → Text + Translate")

model = whisper.load_model("small")  # грузим один раз при старте
translator = Translator()

@app.post("/transcribe_translate")
async def transcribe_and_translate(file: UploadFile = File(...)):
    # Сохраняем файл во временную директорию
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    if not os.path.exists(tmp_path):
        raise FileNotFoundError("file not foumd")

    # Расшифровка аудио
    turk_text = model.transcribe(tmp_path, language="tr")["text"]

    # Перевод
    translation = await translator.translate(turk_text, src="tr", dest="ru")
    translation = translation.text

    os.remove(tmp_path)  # удаляем временный файл

    return {
        "transcription": turk_text.strip(),
        "translation": translation.strip()
    }
