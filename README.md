# AI_Resume_Ranker (Styled)
**What this is:** A styled, ready-to-run AI Resume Ranker using Flask and NLP (TF-IDF + cosine similarity).

**What I included:** 
- Full project code (Flask backend + resume ranking logic)
- Styled frontend (modern colorful design with CSS)
- Sample job description and 2 sample resumes (as .txt files — the app also supports .pdf if PyMuPDF is installed)
- Instructions to run locally in VS Code or any online IDE (Replit / Render)
- A ZIP ready for download

## Quick setup (locally)
1. Open the project folder in VS Code.
2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open your browser at http://127.0.0.1:5000

## Notes
- The app supports `.txt` resumes (included) and `.pdf` resumes if `PyMuPDF` (fitz) is available.
- Replace the sample resumes in the `resumes/` folder with real PDF resumes for production testing.
- To upload to GitHub: create a new repo and push the folder; see git steps in the earlier chat.
