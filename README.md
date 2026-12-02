# Vastu AI Phase 2 — AI image analysis

## 1. Install dependencies

```powershell
pip install -r requirements.txt
```

## 2. Set your API key (PowerShell, current terminal only)

```powershell
$env:OPENAI_API_KEY="YOUR_API_KEY_HERE"
```

Replace `YOUR_API_KEY_HERE` with your actual API key. Never share the key or commit it to Git.

## 3. Run

```powershell
streamlit run app.py
```

The app sends the uploaded image to the configured AI provider for analysis. This demo does not save uploaded images or reports to a database.
