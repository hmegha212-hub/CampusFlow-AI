def exam_agent(question, context):

    q = question.lower()

    if "timetable" in q or "schedule" in q:
        task = "Find the exam timetable and provide subject-wise exam dates."

    elif "next exam" in q or "upcoming exam" in q:
        task = "Identify the next upcoming examination and its subject."

    elif "hall ticket" in q:
        task = "Find hall ticket information and explain availability."

    elif "result" in q or "marks" in q:
        task = "Find examination results and marks information."

    elif "fee" in q:
        task = "Check whether examination fee information is available."

    else:
        task = "Answer examination-related questions using college documents."

    return {
        "agent": "Advanced Exam Agent",
        "task": task,
        "question": question,
        "context": context
    }