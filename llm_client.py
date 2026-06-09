def generate_response(context, resume_text):
    if not context:
        return "No matching jobs found"

    return f"""
Resume Summary:
{resume_text[:200]}

Top Job Matches:
{context}

Suggestions:
- Improve relevant skills
- Add more projects
"""