# 🛡️ SmartSpam
### AI-Powered Spam Detection System

SmartSpam is a machine learning-based application designed to detect unwanted and suspicious messages in SMS and Emails. It uses Natural Language Processing (NLP) and Machine Learning algorithms to classify messages as Spam or Ham (Not Spam).

🌐 **Live Website:** https://spam-detection-k8y8ybgkvdmwryvzt86k7c.streamlit.app/

---

## ✨ Features

- SMS Spam Detection
- Email Spam Detection
- Machine Learning-based Classification
- Text Preprocessing and Feature Extraction
- Instant Spam Detection Results
- Simple and User-Friendly Web Interface

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Natural Language Processing (NLP)
- CountVectorizer
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Streamlit
- Joblib and Pickle

## 🤖 Machine Learning Models

SmartSpam uses two separate trained models:

| Detection Type | Algorithm | Vectorization |
|---|---|---|
| SMS Detection | Multinomial Naive Bayes | CountVectorizer |
| Email Detection | Multinomial Naive Bayes | TF-IDF Vectorizer |

## ⚙️ How It Works

1. Select SMS Detection or Email Detection.
2. Enter or paste the message.
3. Click the Check Message button.
4. The text is preprocessed.
5. The trained machine learning model analyzes the message.
6. The result is displayed as Spam or Ham.

## 📂 Project Structure

```text
SmartSpam/
│
├── app.py
├── sms_model.pkl
├── sms_vectorizer.pkl
├── email_model.pkl
├── email_vectorizer.pkl
├── requirements.txt
└── README.md
```

## 🚀 Installation and Setup

**Step 1: Clone the Repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**Step 2: Navigate to the Project Folder**

```bash
cd smart-spam
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**Step 4: Run the Application**

```bash
python -m streamlit run app.py
```

## 🎯 Project Objective

The objective of SmartSpam is to demonstrate the practical application of Machine Learning and Natural Language Processing in identifying unwanted messages and improving awareness of potentially suspicious communication.

## ⚠️ Disclaimer

SmartSpam is an educational project. Machine learning predictions may occasionally be incorrect. Always verify suspicious messages independently.

## 📌 Project Status

**Completed – Successfully Deployed**

Built using Python, Machine Learning and Streamlit.

---

⭐ If you find SmartSpam interesting, don't forget to star the repository!
