from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import os
import tempfile
from pathlib import Path
from fastapi.responses import FileResponse
from deepfilter import cancelnoisewithdeepfilter, convert_wav_to_mp3


app = FastAPI()
# Allow all origins (or restrict to specific ones)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "audio_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/deepfilter")
async def deepfilter(file1: UploadFile):
     # Save the uploaded file to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
        content = await file1.read()
        tmp_file.write(content)
        tmp_file_path = tmp_file.name  # e.g., "/tmp/tmplk9x7qz0.mp3"

    # Call the noise cancellation function with the file path
    enhanced_wav = cancelnoisewithdeepfilter(tmp_file_path)
    fn = "enhanced_audio.mp3"
    if enhanced_wav.endswith(".mp3"):
        enhanced_wav = convert_wav_to_mp3(enhanced_wav,fn)
    # Return the enhanced audio as a downloadable file
    
    return FileResponse(enhanced_wav, filename=fn, media_type="audio/mp3")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app:app",  # <filename>:<FastAPI instance>
        host="127.0.0.1",
        port=8000,
        reload=True
    )