import os
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Try to import PyMuPDF (fitz) for PDF text extraction; if unavailable, we still support .txt resumes.
try:
    import fitz  # PyMuPDF
    _HAS_FITZ = True
except Exception:
    _HAS_FITZ = False

# Use spaCy for preprocessing if available, otherwise fallback to simple cleaning.
try:
    import spacy
    nlp = spacy.load('en_core_web_sm')
    _HAS_SPACY = True
except Exception:
    nlp = None
    _HAS_SPACY = False

def extract_text_from_pdf(pdf_path):
    if not _HAS_FITZ:
        raise RuntimeError('PyMuPDF (fitz) not installed. Install it to extract text from PDFs.')
    text = ''
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text += page.get_text()
    return text

def read_resume(path):
    # Supports .txt and .pdf (if fitz available)
    _, ext = os.path.splitext(path.lower())
    if ext == '.txt':
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif ext == '.pdf':
        return extract_text_from_pdf(path)
    else:
        # Try reading as text fallback
        try:
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception:
            return ''

def preprocess(text):
    text = str(text)[:1000000]  # cap length for safety
    if _HAS_SPACY:
        doc = nlp(text.lower())
        tokens = [token.lemma_ for token in doc if token.is_alpha and not token.is_stop]
        return ' '.join(tokens)
    else:
        # Simple fallback cleanup
        import re
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        text = ' '.join([w for w in text.split() if len(w)>1])
        return text

def rank_resumes(jd_text, resume_folder):
    jd_clean = preprocess(jd_text)
    resumes = []
    texts = []

    for file in os.listdir(resume_folder):
        if file.startswith('.'):
            continue
        path = os.path.join(resume_folder, file)
        if os.path.isfile(path) and (file.lower().endswith('.pdf') or file.lower().endswith('.txt') or file.lower().endswith('.docx')):
            resumes.append(file)
            try:
                txt = read_resume(path)
            except Exception as e:
                txt = ''
            texts.append(preprocess(txt))

    if len(texts) == 0:
        # No resumes found
        df = pd.DataFrame({'Resume': [], 'Matching Score': []})
        return df

    vectorizer = TfidfVectorizer(ngram_range=(1,2), max_df=0.85, min_df=1)
    vectors = vectorizer.fit_transform([jd_clean] + texts)
    jd_vec = vectors[0:1]
    resume_vecs = vectors[1:]

    similarities = cosine_similarity(jd_vec, resume_vecs)[0]

    df = pd.DataFrame({
        'Resume': resumes,
        'Matching Score': [round(float(score)*100,2) for score in similarities]
    }).sort_values(by='Matching Score', ascending=False).reset_index(drop=True)

    return df
