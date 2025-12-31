import streamlit as st
import google.generativeai as genai

st.title("AI Study Assistant")

# Gemini API key
api_key = "api key"
genai.configure(api_key=api_key)

# Use the Gemini Flash 2.5 model
model = genai.GenerativeModel('gemini-2.5-flash')

if "history" not in st.session_state:
    st.session_state.history = []

uploaded_file = st.file_uploader("Upload your study document (TXT only)", type=["txt"])

doc_text = ""
if uploaded_file is not None:
    file_bytes = uploaded_file.read()
    try:
        doc_text = file_bytes.decode("utf-8")
        st.success("File uploaded! You can now ask questions based on this text.")
        st.write(doc_text[:500] + "...")
    except Exception:
        st.error("Couldn't read the file. Upload plain text (.txt) files only for now.")

user_input = st.text_input("Ask a study question or request a summary:")

if user_input:
    if doc_text:
        context = f"Refer to this document:\n{doc_text}\n\n{user_input}"
    else:
        context = user_input

    response = model.generate_content(context)
    answer = response.text.strip() if hasattr(response, "text") else str(response)
    st.session_state.history.append({"role": "user", "content": user_input})
    st.session_state.history.append({"role": "assistant", "content": answer})
    st.write(answer)
