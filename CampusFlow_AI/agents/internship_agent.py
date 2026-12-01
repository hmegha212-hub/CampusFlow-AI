def internship_agent(question, context):

    q = question.lower()

    if "deadline" in q or "last date" in q:
        task = "Find internship application deadlines and important dates."

    elif "orientation" in q:
        task = "Find internship orientation date, time and instructions."

    elif "eligibility" in q or "eligible" in q:
        task = "Find internship eligibility criteria."

    elif "training" in q:
        task = "Find training schedules and program details."

    elif "placement" in q or "job" in q:
        task = "Find placement and job-related information."

    elif "resume" in q or "interview" in q:
        task = "Find resume and interview-related information."

    else:
        task = "Answer internship-related questions using college documents."

    return {
        "agent": "Advanced Internship Agent",
        "task": task,
        "question": question,
        "context": context
    }