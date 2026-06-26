# 🔐 Phishing Email Detector

A simple web-based **Phishing Email Detection System** built with **Python** and **Streamlit**. The application analyzes email content using keyword matching and link analysis to identify potential phishing attempts and calculates a risk score.

---

## 📌 Features

* 🔍 Detects phishing-related keywords
* 🔗 Identifies URLs in email content
* ⚠️ Detects suspicious domains (e.g. `.ru`, `.xyz`)
* 📊 Calculates a phishing risk score
* 🎯 Classifies emails as:

  * ✅ Safe
  * ⚠️ Moderate Risk
  * 🚨 High Risk
  * 🚨 Phishing (High Confidence)
* 📋 Displays detected keywords and suspicious links
* 💡 Provides security recommendations
* 📝 Includes a sample phishing email for testing

---

## 🛠️ Technologies Used

* Python 3
* Streamlit
* Regular Expressions (`re`)
* HTML/CSS (for UI styling)

---

## 🚀 Installation

1. Clone the repository

```bash
git clone https://github.com/khushi6789/Phishing-email-detector-.git
```

2. Open the project folder

```bash
cd Phishing-email-detector-
```

3. Install the required package

```bash
pip install streamlit
```

4. Run the application

```bash
streamlit run app.py
```

---

## 📖 How It Works

1. Paste the email content into the text box.
2. Click **Analyze Email**.
3. The system:

   * Searches for phishing keywords.
   * Detects URLs in the email.
   * Checks for suspicious domains.
   * Calculates a risk score.
4. The application displays the phishing risk level and security recommendations.

---

## 📊 Risk Score

| Score | Result                        |
| ----- | ----------------------------- |
| 0     | ✅ Safe                        |
| 1–3   | ⚠️ Moderate Risk              |
| 4–7   | 🚨 High Risk                  |
| 8+    | 🚨 Phishing (High Confidence) |

---

## 📂 Project Structure

```
Phishing-email-detector-/
│
├── app.py
└── README.md
```

---

## 🔮 Future Improvements

* Machine Learning-based detection
* Email file upload support
* Real-time email scanning
* More phishing detection rules
* Enhanced UI and analytics

---

## 👩‍💻 Author

**Khushi Kumari**

GitHub: https://github.com/khushi6789

---

## 📜 License

This project is created for educational and learning purposes.
