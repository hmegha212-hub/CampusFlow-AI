import streamlit as st
import os

st.set_page_config(page_title="CampusFlow AI", page_icon="🎓")
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #1f3c88;
}
</style>
""")
st.title("🎓 CampusFlow AI")
st.write("Ask questions about college notifications, exams, fees, holidays and internships.")

documents_folder = "documents"

documents = {
    "exam": "exam_notification.txt",
    "timetable": "exam_timetable.txt",
    "fee": "fee_notice.txt",
    "fees": "fee_notice.txt",
    "holiday": "holiday_notice.txt",
    "internship": "internship_notice.txt"
}

question = st.text_input("Ask your question:")

if question:
    q = question.lower()
    selected_file = None

    if "timetable" in q or "time table" in q:
        selected_file = "exam_timetable.txt"
    elif "exam" in q:
        selected_file = "exam_notification.txt"
    elif "fee" in q or "fees" in q or "payment" in q:
        selected_file = "fee_notice.txt"
    elif "holiday" in q or "leave" in q:
        selected_file = "holiday_notice.txt"
    elif "internship" in q:
        selected_file = "internship_notice.txt"

    if selected_file:
        file_path = os.path.join(documents_folder, selected_file)

        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()

            st.subheader("📄 Answer from college documents")
            st.success(content)
            st.caption(f"Source: {selected_file}")
        else:
            st.warning("Document not found.")
    else:
        st.warning("Sorry, I could not find this information in the college documents.")

st.sidebar.title("📚 Available Documents")

for filename in os.listdir(documents_folder):
    st.sidebar.write("• " + filename)