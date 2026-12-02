# TraceLess – Personal Digital Exposure Monitoring System

**TraceLess** is a web-based cybersecurity application that helps users monitor their digital exposure by checking whether their email addresses appear in publicly reported data breaches.

The application integrates the **XposedOrNot API** to retrieve available breach information, calculates a Digital Exposure Score, and classifies the user's exposure into different risk levels. It also provides security recommendations, scan history, periodic check reminders, and AI-powered security explanations using locally hosted Ollama with the Llama 3.2 (3B) model.

The main goal of TraceLess is to make cybersecurity awareness simple, accessible, and understandable for everyone.

---

## 🎯 Project Objectives

- Identify email addresses appearing in publicly available data breach records.
- Calculate a Digital Exposure Score based on detected breaches.
- Classify digital exposure into different risk levels.
- Provide useful security recommendations.
- Maintain previous scan records using a database.
- Store reminders for future digital exposure checks.
- Generate easy-to-understand AI-powered security explanations.

---

## ✨ Key Features

### 1. Email Exposure Scanner
Allows users to enter their email address and check available data breach records through the XposedOrNot API.

### 2. Digital Exposure Score
Calculates a digital exposure score out of 100 based on the number of detected breaches.

### 3. Risk Level Classification
Categorizes digital exposure into four risk levels:

- Low
- Moderate
- High
- Very High

### 4. Security Recommendations
Provides security suggestions such as:
- Changing passwords of affected accounts.
- Enabling Two-Factor Authentication (2FA).
- Monitoring suspicious login activity.

### 5. Scan History
Uses SQLite to store previous scan records, detected breach counts, exposure scores, and risk levels.

### 6. Reminder System
Stores reminders to encourage users to check their digital exposure again after 30 days.

### 7. AI Security Assistant
Integrates Ollama with the Llama 3.2 (3B) model to generate simple security explanations in three short bullet points.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | User interface and styling |
| JavaScript | Frontend interactions |
| SQLite | Database management |
| XposedOrNot API | Email breach checking |
| Ollama | Local AI integration |
| Llama 3.2 (3B) | AI-powered security explanations |

---

## 🏗️ Project Architecture

```text
                 User
                   |
                   v
             Frontend UI
          (HTML, CSS, JavaScript)
                   |
                   v
             Flask Backend
                   |
          +--------+---------+
          |                  |
          v                  v
    XposedOrNot API      SQLite Database
          |                  |
          v                  v
    Breach Detection     Scan History
          |
          v
    Risk Assessment
          |
          v
    Exposure Score
          |
          v
    Security Recommendations
          |
          v
     Ollama AI Assistant
          |
          v
       Final Results
```

---

## ⚙️ How TraceLess Works

1. The user enters an email address through the web interface.
2. The frontend sends the request to the Flask backend.
3. Flask communicates with the XposedOrNot API.
4. Available breach records are retrieved.
5. The application calculates the Digital Exposure Score and determines the risk level.
6. Scan results are stored in the SQLite database.
7. Security recommendations are generated based on the results.
8. Ollama generates simple explanations of the security results.
9. Users can view their previous scan history and stored reminders.

---

## 📂 Project Structure

```text
Mini_project/
│
├── frontend/
│   ├── script.js
│   ├── t.css
│   └── t.html
│
├── score/
│   ├── app.py
│   ├── database.py
│   └── score.py
│
├── traceless_ai.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation and Setup

### Prerequisites

Make sure the following software is installed:

- Python
- Flask and required Python packages
- Ollama
- Llama 3.2 (3B) model

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd Mini_project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv