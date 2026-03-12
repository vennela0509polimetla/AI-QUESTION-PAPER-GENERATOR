import streamlit as st
import PyPDF2
import re
import random

# -------------------------
# Read PDF
# -------------------------
def read_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


# -------------------------
# Extract Topics from syllabus
# -------------------------
def extract_topics(text):

    lines = text.split("\n")

    topics = []

    for line in lines:

        line = line.strip()

        # remove numbering
        line = re.sub(r'^\d+(\.\d+)*', '', line)

        if len(line) > 5 and len(line) < 100:
            topics.append(line)

    topics = list(dict.fromkeys(topics))

    return topics


# -------------------------
# Generate MCQs
# -------------------------
def generate_mcqs(topics):

    questions = ""

    for i in range(10):

        topic = random.choice(topics)

        questions += f"Q{i+1}. What is {topic}?\n"
        questions += "A) Definition\n"
        questions += "B) Example\n"
        questions += "C) Application\n"
        questions += "D) None of the above\n\n"

    return questions


# -------------------------
# Generate Short Answers
# -------------------------
def generate_short(topics):

    questions = ""

    for i in range(10):

        topic = random.choice(topics)

        questions += f"Q{i+1}. Explain {topic}. (2 Marks)\n\n"

    return questions


# -------------------------
# Medium Questions
# -------------------------
def generate_medium(topics):

    questions = ""

    for i in range(5):

        topic = random.choice(topics)

        questions += f"Q{i+1}. Describe the concept of {topic}. (6 Marks)\n\n"

    return questions


# -------------------------
# Long Questions
# -------------------------
def generate_long(topics):

    questions = ""

    for i in range(4):

        topic = random.choice(topics)

        questions += f"Q{i+1}. Explain {topic} in detail with examples. (10 Marks)\n\n"

    return questions


# -------------------------
# Streamlit UI
# -------------------------
st.title("📚 AI Question Paper Generator")

st.write("Upload syllabus PDF → Generate Question Paper (100 Marks)")

uploaded_file = st.file_uploader("Upload Syllabus PDF", type=["pdf"])

if uploaded_file:

    text = read_pdf(uploaded_file)

    topics = extract_topics(text)

    st.success(f"{len(topics)} topics extracted from syllabus")

    if st.button("Generate Question Paper"):

        mcqs = generate_mcqs(topics)
        short = generate_short(topics)
        medium = generate_medium(topics)
        long = generate_long(topics)

        paper = f"""
=============================
        QUESTION PAPER
          Total: 100 Marks
=============================

SECTION A (MCQ) – 10 Marks

{mcqs}

SECTION B (Short Answer) – 20 Marks

{short}

SECTION C (Medium Questions) – 30 Marks

{medium}

SECTION D (Long Questions) – 40 Marks

{long}
"""

        st.text_area("Generated Question Paper", paper, height=500)