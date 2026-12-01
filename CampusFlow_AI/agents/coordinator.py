import requests

from agents.exam_agent import exam_agent
from agents.fees_agent import fees_agent
from agents.internship_agent import internship_agent


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"


# ==========================================
# 1. AI CLASSIFICATION
# ==========================================

def ai_classification(question):

    prompt = f"""
Classify this college question into exactly ONE category:
EXAM, FEES, INTERNSHIP, GENERAL.

Rules:
- Fees, payments and scholarships = FEES.
- Exams, examination timetable and hall tickets = EXAM.
- Internships, placements and training = INTERNSHIP.
- Holidays and class reopening = GENERAL.

Question: {question}

Return only the category name.
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )

        response.raise_for_status()

        answer = response.json()["response"].strip().upper()

        for category in ["EXAM", "FEES", "INTERNSHIP", "GENERAL"]:
            if answer == category:
                return category

    except Exception:
        return None

    return None


# ==========================================
# 2. KEYWORD CLASSIFICATION
# ==========================================

def keyword_classification(question):

    q = question.lower().strip()

    # FOLLOW-UP EXAM QUESTIONS

    followup_exam_keywords = [
        "second exam",
        "third exam",
        "first exam",
        "second one",
        "third one",
        "first one",
        "next one",
        "next exam",
        "another exam",
        "what about the second",
        "what about the third",
        "what about the first",
        "what is the next one",
        "upcoming exam",
        "upcoming examination"
    ]

    if any(word in q for word in followup_exam_keywords):
        return "EXAM", ["exam follow-up"]

    # HOLIDAY KEYWORDS

    holiday_keywords = [
        "holiday",
        "christmas",
        "college closed",
        "classes resume",
        "class resume",
        "regular classes",
        "reopen",
        "reopening"
    ]

    # FEES KEYWORDS

    fee_keywords = [
        "fee",
        "fees",
        "payment",
        "scholarship",
        "dues",
        "receipt",
        "tuition",
        "semester fee"
    ]

    # INTERNSHIP KEYWORDS

    internship_keywords = [
        "internship",
        "intern",
        "placement",
        "training",
        "job",
        "career",
        "resume",
        "interview",
        "orientation"
    ]

    # EXAM KEYWORDS

    exam_keywords = [
        "exam",
        "examination",
        "timetable",
        "subject",
        "hall ticket",
        "marks",
        "result",
        "schedule",
        "next paper"
    ]

    if any(word in q for word in holiday_keywords):
        return "GENERAL", holiday_keywords

    if any(word in q for word in fee_keywords):
        return "FEES", fee_keywords

    if any(word in q for word in internship_keywords):
        return "INTERNSHIP", internship_keywords

    if any(word in q for word in exam_keywords):
        return "EXAM", exam_keywords

    return None, []


# ==========================================
# 3. MAIN COORDINATOR
# ==========================================

def coordinator(question, context):

    keyword_category, matched_keywords = keyword_classification(
        question
    )

    if keyword_category is not None:

        category = keyword_category
        method = "Keyword-Based Classification"
        confidence = 95

    else:

        category = ai_classification(question)

        if category not in [
            "EXAM",
            "FEES",
            "INTERNSHIP",
            "GENERAL"
        ]:

            category = "GENERAL"

        method = "Qwen AI Classification"
        confidence = 90

    # ======================================
    # 4. AGENT ROUTING
    # ======================================

    if category == "EXAM":

        result = exam_agent(question, context)

        selected_agent = "Advanced Exam Agent"

    elif category == "FEES":

        result = fees_agent(question, context)

        selected_agent = "Advanced Fees Agent"

    elif category == "INTERNSHIP":

        result = internship_agent(question, context)

        selected_agent = "Advanced Internship Agent"

    else:

        result = {
            "task": "Handle general college questions",
            "question": question,
            "context": context
        }

        selected_agent = "General Coordinator"

    # ======================================
    # 5. STANDARDIZE AGENT DETAILS
    # ======================================

    result["agent"] = selected_agent
    result["selected_agent"] = selected_agent

    result["confidence"] = confidence

    result["matched_keywords"] = matched_keywords

    result["classification_method"] = method

    result["category"] = category

    return result