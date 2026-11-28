# Sanjeevani Vision AI

Sanjeevani Vision AI is a small web app for exploring medicine packaging with an AI vision model. Upload a clear photo of a medicine strip or bottle, and the app returns information such as the medicine name and composition, common uses, and possible side effects in Hinglish.

> **Medical safety:** AI-generated information can be incomplete or incorrect. This app is for educational purposes only, not for diagnosis or treatment. Always verify medicine information with a qualified doctor or pharmacist before taking any medicine.

## Features

- Upload a medicine image in JPG, PNG, or WebP format.
- Validate the uploaded image before sending it for analysis.
- Ask the Groq vision model for medicine details in accessible Hinglish.
- View the result in a Streamlit interface.
- Use the FastAPI endpoint directly or explore the API through its interactive documentation.

## How it works

```text
Browser
  └── Streamlit frontend (frontend.py)
        └── FastAPI backend (main.py)
              └── Medicine scan route (routes/medicine_route.py)
                    └── Groq vision API
```

The frontend posts an uploaded image to `POST /api/v1/scan-medicine`. The backend checks the image type and validity, then sends it to the configured Groq model for analysis.

## Requirements

- Python 3.9 or newer
- A Groq API key with access to the vision model configured in `routes/medicine_route.py`

## Setup

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/HP04Harsh/Sanjeevani-Medicine-AI.git
   cd Sanjeevani-Medicine-AI
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your API key:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   ```

   Keep this file private. Do not commit or share your API key.

## Run the application

Start the FastAPI backend from the project root:

```bash
uvicorn main:app --reload
```

In a second terminal, activate the same virtual environment and start Streamlit:

```bash
streamlit run frontend.py
```

The Streamlit app is available at `http://localhost:8501`. The backend API is available at `http://127.0.0.1:8000`, and its interactive docs are at `http://127.0.0.1:8000/docs`.

The frontend currently connects to the backend at `http://127.0.0.1:8000`. If you deploy the backend elsewhere, update `BACKEND_URL` in `frontend.py` to match its address.

## API

### `POST /api/v1/scan-medicine`

Upload an image as multipart form data using the field name `file`.

Example:

```bash
curl -X POST "http://127.0.0.1:8000/api/v1/scan-medicine" \
  -F "file=@medicine.jpg"
```

Successful responses contain a `status` and the generated `medicine_info`. Unsupported or invalid images return an HTTP 400 response; errors from the Groq request return an HTTP 500 response.

## Project structure

```text
.
├── frontend.py                 # Streamlit user interface
├── main.py                     # FastAPI application
├── requirements.txt            # Python dependencies
└── routes/
    └── medicine_route.py       # Image validation and medicine scan endpoint
```

## Limitations

- Results depend on image quality and the availability and output of the configured Groq model.
- The app does not verify medicine identity against an authoritative drug database.
- The backend currently limits uploads by accepted image type, but does not configure a maximum upload size.
- The frontend backend address is currently configured in the source code.

## License

No license is currently specified. Unless a license is added, all rights remain with the repository owner.
