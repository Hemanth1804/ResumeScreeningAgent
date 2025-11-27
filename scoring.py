from sentence_transformers import SentenceTransformer, util
import PyPDF2, io
from docx import Document

model = SentenceTransformer('all-MiniLM-L6-v2')

def extract_pdf_text(bytes_data):
    reader = PyPDF2.PdfReader(io.BytesIO(bytes_data))
    return " ".join(p.extract_text() or "" for p in reader.pages)

def extract_docx_text(bytes_data):
    doc = Document(io.BytesIO(bytes_data))
    return " ".join(p.text for p in doc.paragraphs)

def rank_resumes(job_description, resumes):
    jd_emb = model.encode(job_description, convert_to_tensor=True)
    out = []

    for r in resumes:
        r.seek(0)
        data = r.read()

        if r.name.lower().endswith(".pdf"):
            text = extract_pdf_text(data)
        elif r.name.lower().endswith(".docx"):
            text = extract_docx_text(data)
        else:
            text = data.decode(errors="ignore")

        res_emb = model.encode(text, convert_to_tensor=True)
        score = util.cos_sim(jd_emb, res_emb).item()*100

        out.append({"filename": r.name, "match_score": round(score, 2)})

    return sorted(out, key=lambda x: x["match_score"], reverse=True)
