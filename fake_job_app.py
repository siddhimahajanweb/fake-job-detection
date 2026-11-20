
import streamlit as st
import numpy as np
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Page configuration
st.set_page_config(
    page_title="Fake Job Posting Detection",
    page_icon="🔍",
    layout="centered"
)

# Load saved RNN model
@st.cache_resource
def load_rnn_model():
    import pickle
    with open(r"C:\fake_job\fake_job_model2.pkl", "rb") as f:
        return pickle.load(f)

model = load_rnn_model()

# Load the same tokenizer used during training
with open("tokenizer.pkl", "rb") as file:
    tokenizer = pickle.load(file)

# Set this to the sequence length used during training
MAX_LEN = 200

# App title
st.title("🔍 Fake Job Posting Detection")
st.write(
    "Check whether a job posting appears genuine or potentially fraudulent."
)

# User input
job_text = st.text_area(
    "Enter Job Description",
    placeholder="Paste the job title, description, requirements, or full job posting here..."
)

# Prediction
if st.button("Check Job Posting"):
    if not job_text.strip():
        st.warning("Please enter a job description.")
    else:
        # Convert text into sequences
        sequence = tokenizer.texts_to_sequences([job_text])

        # Pad sequences to the training length
        padded_sequence = pad_sequences(
            sequence,
            maxlen=MAX_LEN,
            padding="post",
            truncating="post"
        )

        # Predict
        prediction = model.predict(padded_sequence, verbose=0)
        score = float(np.asarray(prediction).reshape(-1)[0])

        # Assumes sigmoid output and label 1 = Fake, 0 = Real
        if score >= 0.5:
            st.error("⚠️ This job posting may be FAKE.")
        else:
            st.success("✅ This job posting appears REAL.")

        st.write(f"Model prediction score: {score:.4f}")
        st.caption(
            "This is a model prediction, not a guarantee that a job is genuine or fraudulent."
        )
