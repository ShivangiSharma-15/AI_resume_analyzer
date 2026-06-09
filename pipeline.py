from app.rag.vector_store import VectorStore

def run_rag(resume_text):
    with open("data/jobs.txt", "r", encoding="utf-8") as f:
        jobs = f.readlines()

    vector_store = VectorStore(jobs)

    top_jobs = vector_store.search(resume_text)

    from app.llm.llm_client import generate_response

    response = generate_response("\n".join(top_jobs), resume_text)

    return response
