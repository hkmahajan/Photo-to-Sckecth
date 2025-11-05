# Photo → Sketch (local)

This small web app converts an uploaded photo into a pencil-style sketch locally using OpenCV.

Getting started (Windows / PowerShell):

1. Create and activate a Python environment (recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run the app:

```powershell
python app.py
```

4. Open http://127.0.0.1:5000 in your browser. Upload a photo and a file called `sketch.png` will be downloaded.

Notes and next steps:
- This project uses a classic OpenCV dodge-blend technique for a fast pencil sketch effect.
- If you want a true AI-based sketch (e.g., style transfer or a learned pencil-sketch model) you can integrate a hosted model (Replicate, Hugging Face Inference API, or OpenAI image models). Add instructions or an API key in a `.env` file and extend `utils/sketch.py` to call that service.

License: MIT (add your own license file if needed)
