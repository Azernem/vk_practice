from main import app
import pytest
from fastapi.testclient import TestClient

client = TestClient(app)

def test_transcribe_translate():
    with open("Dir/audio1.mp3", "rb") as f:
        files = {"file": ("audio1.mp3", f, "audio/mpeg")}
        response = client.post("/transcribe_translate", files=files)
        
    response = response.json()

    assert "transcription" in response
    assert "translation" in response
    assert len(response["transcription"])
    assert len(response["translation"])
    print(response["transcription"], response["translation"], sep = "/n") 
    print(" end")