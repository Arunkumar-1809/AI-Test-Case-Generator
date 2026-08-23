# AI Test Case Generator

Paste a requirement or user story, and Gemini generates structured test
cases (positive, negative, edge, boundary) that you can view, filter,
and download as CSV or Excel.

## How it works

1. You enter a requirement in the text box.
2. The app sends a structured prompt to the Gemini API asking for a
   fixed-format JSON list of test cases.
3. The response is parsed into a table and shown in the app, with
   CSV/Excel export.

## Project structure

```
ai-test-case-generator/
├── app.py                  # Streamlit UI
├── utils/
│   └── gemini_client.py    # Gemini API call + prompt + JSON parsing
├── requirements.txt
├── .env.example
├── .gitignore
├── sample_requirement.txt  # example input to try the app with
└── README.md
```

## 1. Local setup

1. Create a virtual environment and install dependencies:
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS/Linux
   python -m pip install -r requirements.txt
   ```

2. Get a free Gemini API key at https://aistudio.google.com/apikey
   (sign in with a Google account, click "Create API key" — no billing
   required for the free tier).

3. Copy `.env.example` to `.env` and add your key:
   ```
   cp .env.example .env
   ```
   Edit `.env`:
   ```
   GEMINI_API_KEY=your_key_here
   ```

4. Run the app:
   ```
   python -m streamlit run app.py
   ```

5. Try it with `sample_requirement.txt` — paste its contents into the
   text box, click Generate, confirm the table and CSV/Excel downloads
   work.

## 2. Push to GitHub

1. Make sure `.env` is NOT tracked — `.gitignore` already excludes it,
   but double check before your first commit:
   ```
   git status
   ```
   `.env` should not appear in the list of files to be committed.

2. Initialize and push:
   ```
   git init
   git add .
   git commit -m "Project 3: AI Test Case Generator (Streamlit + Gemini)"
   ```

3. Create a new repo on GitHub (via the website — "New repository"),
   then connect and push:
   ```
   git remote add origin https://github.com/Arunkumar1828/ai-test-case-generator.git
   git branch -M main
   git push -u origin main
   ```
   (adjust the repo name/URL to whatever you create)

## 3. Deploy to Streamlit Community Cloud

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click "New app".
3. Pick the repo you just pushed, branch `main`, main file `app.py`.
4. Before deploying, click "Advanced settings" → "Secrets" and add:
   ```
   GEMINI_API_KEY = "your_key_here"
   ```
   (This is how the key gets to the deployed app — it never lives in
   the GitHub repo itself.)
5. Click "Deploy". Wait for the build to finish.
6. You'll get a public URL like `https://your-app-name.streamlit.app`
   — test it the same way you tested it locally.

## 4. Add it to your portfolio

- Put the GitHub repo link and the live Streamlit URL on your resume
  and LinkedIn under this project.
- Suggested one-liner: "Built an AI-powered test case generator using
  the Gemini API and Streamlit — takes a plain-English requirement and
  produces structured positive/negative/edge test cases, exportable to
  CSV/Excel."

## Notes for interviews

- Demonstrates: prompt engineering for structured JSON output, LLM API
  integration, error handling around model responses, and a usable QA
  tool (not just a script).
- The API call is isolated in `utils/gemini_client.py` behind a single
  `generate_test_cases()` function — swapping to a different provider
  (Claude, OpenAI) later would only mean rewriting that one file.
