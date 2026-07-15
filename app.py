import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

from transcript import get_transcript
from chunks import create_chunks
from database import create_retriever

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("🎥 YouTube Transcript RAG")

video_id = st.text_input("Enter YouTube Video ID")

if st.button("Load Video"):

    text = get_transcript(video_id)

    chunks = create_chunks(text)

    retriever = create_retriever(chunks)

    st.session_state.retriever = retriever

    st.success("Transcript Loaded Successfully!")

if "retriever" in st.session_state:

    question = st.text_input("Ask your question")

    if st.button("Ask"):

        docs = st.session_state.retriever.invoke(question)

        context = "\n".join(doc.page_content for doc in docs)

        prompt = f"""
Answer only from the transcript.

Transcript:
{context}

Question:
{question}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        st.write(response.choices[0].message.content)