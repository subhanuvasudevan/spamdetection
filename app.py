
import streamlit as st
import pickle
import joblib
import re
import string

# --------------------------------
# 1. LOAD TRAINED MODELS
# --------------------------------

# SMS model and vectorizer
with open("sms_model.pkl", "rb") as file:
    sms_model = pickle.load(file)

with open("sms_vectorizer.pkl", "rb") as file:
    sms_vectorizer = pickle.load(file)

# Email model and vectorizer
email_model = joblib.load("email_model.pkl")
email_vectorizer = joblib.load("email_vectorizer.pkl")


# --------------------------------
# 2. TEXT PREPROCESSING
# --------------------------------

# SMS preprocessing
def clean_sms(text):
    text = str(text).lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    return text


# Email preprocessing
# Matches the cleaning function in the training notebook
def clean_email(text):

    text = str(text)

    # Convert to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)

    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)

    # Remove punctuation
    text = text.translate(
        str.maketrans('', '', string.punctuation)
    )

    # Remove numbers
    text = re.sub(r'\d+', '', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


# --------------------------------
# 3. STREAMLIT INTERFACE
# --------------------------------

st.set_page_config(
    page_title="SmartSpam",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ SmartSpam")

st.subheader("AI-Powered Spam Detection System")

st.write(
    "Detect unwanted spam messages in SMS and Emails."
)


# --------------------------------
# 4. SELECT DETECTION TYPE
# --------------------------------

option = st.selectbox(
    "Choose Detection Type",
    ["SMS Detection", "Email Detection"]
)


# --------------------------------
# 5. MESSAGE INPUT
# --------------------------------

user_message = st.text_area(
    "Enter your message here:",
    height=180,
    placeholder="Paste your message here..."
)


# --------------------------------
# 6. PREDICTION
# --------------------------------

if st.button("Check Message", type="primary"):

    if not user_message.strip():

        st.warning("Please enter a message.")

    else:

        # SMS prediction
        if option == "SMS Detection":

            processed_message = clean_sms(user_message)

            message_vector = sms_vectorizer.transform(
                [processed_message]
            )

            prediction = sms_model.predict(
                message_vector
            )[0]

            is_spam = str(prediction).strip().lower() == "spam"

        # Email prediction
        else:

            processed_message = clean_email(user_message)

            message_vector = email_vectorizer.transform(
                [processed_message]
            )

            prediction = email_model.predict(
                message_vector
            )[0]

            # Email notebook mapping:
            # 0 = Ham
            # 1 = Spam

            is_spam = int(prediction) == 1

        # Display result
        st.divider()

        st.subheader("Detection Result")

        if is_spam:

            st.error("⚠️ This message is SPAM!")

        else:

            st.success("✅ This message is NOT SPAM (HAM).")

        st.caption(
            "SmartSpam prediction is automated and may occasionally be incorrect."
        )
