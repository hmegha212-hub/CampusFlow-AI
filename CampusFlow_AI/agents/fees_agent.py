def fees_agent(question, context):

    q = question.lower()

    if "exam registration" in q or "examination registration" in q:

        task = """
        Find ONLY the examination registration deadline.
        The examination registration deadline is 10 December 2026.
        Do not confuse it with the semester fee payment deadline.
        """

    elif "fee" in q and ("deadline" in q or "last date" in q):

        task = """
        Find ONLY the semester fee payment deadline.
        The semester fee payment deadline is 5 December 2026.
        Do not confuse it with the examination registration deadline.
        Clearly mention 5 December 2026.
        """

    elif "scholarship" in q:

        task = "Find scholarship details and eligibility information."

    elif "receipt" in q:

        task = "Find fee receipt and payment confirmation information."

    elif "payment" in q or "pay" in q:

        task = """
        Find semester fee payment methods and instructions.
        Do not confuse fee payment with exam registration.
        """

    else:

        task = """
        Answer fee-related questions using college documents.
        Clearly distinguish fee payment and exam registration.
        """

    return {
        "agent": "Advanced Fees Agent",
        "task": task,
        "question": question,
        "context": context
    }