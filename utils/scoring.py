from sentence_transformers import util

def ats_score(model, resume_text, job_desc):
    """Calculate ATS score using cosine similarity."""
    resume_emb = model.encode(resume_text, convert_to_tensor=True)
    jd_emb = model.encode(job_desc, convert_to_tensor=True)
    similarity = util.cos_sim(resume_emb, jd_emb).item()
    return round(similarity * 100, 2)
