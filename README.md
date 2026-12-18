# 🛡️ CodeGuardian-AI

A Python static code analysis tool that detects code quality issues, potential security vulnerabilities and optimization opportunities.

## 🚀 Features

- **Code Analysis:** Python AST analysis and Pylint integration.
- **Security Scanner:** Detects potential vulnerabilities using Bandit.
- **Code Optimizer:** Identifies inefficient coding patterns and suggests improvements.
- **Dashboard:** Interactive Streamlit interface.
- **Reports:** Download analysis results in JSON format.

## 🛠️ Tech Stack

- Python
- Streamlit
- AST
- Pylint
- Bandit
- Pandas
- Plotly

## 🔄 Project Flow

```text
       Python Source Code
               |
               v
        Code Input Editor
               |
       +-------+-------+
       |       |       |
       v       v       v
      AST   Bandit  Optimizer
    Analyzer Scanner   Engine
       |       |       |
       v       v       v
     Pylint Security Optimization
    Findings Findings Suggestions
       |       |       |
       +-------+-------+
               |
               v
       Streamlit Dashboard
               |
               v
        JSON Report Export
```

## 📂 Project Structure

```text
CodeGuardian-AI/
│
├── app.py
├── test_analyzer.py
├── test_security.py
├── test_optimizer.py
├── test_integration.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── analyzer.py
│   ├── security.py
│   └── optimizer.py
│
├── samples/
├── reports/
├── screenshots/
└── .gitignore
```

## ⚙️ Installation

**1. Clone repository**

```bash
git clone https://github.com/21vicky/CodeGuardian-AI.git
```

**2. Navigate to project**

```bash
cd CodeGuardian-AI
```

**3. Create virtual environment**

```bash
python -m venv venv
```

**4. Activate environment (Windows)**

```powershell
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run application**

```bash
streamlit run app.py
```

## 📸 Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Code Analysis
![Code Analysis](screenshots/code-analysis.png)

### Security Analysis
![Security Analysis](screenshots/security-analysis.png)

### Optimization Suggestions
![Optimization](screenshots/optimization.png)

## 🧪 Testing

Run individual tests:

```bash
python test_analyzer.py
python test_security.py
python test_optimizer.py
```

Run integration tests:

```bash
python test_integration.py
```

**Integration Testing Results:**

- Clean Code Test: PASSED
- Security Test: PASSED
- Optimization Test: PASSED
- AST Integration: PASSED
- Pylint Integration: PASSED
- Bandit Integration: PASSED

## 📊 Evaluation

| Component | Result |
|---|---|
| AST Analysis | Working |
| Pylint Integration | Working |
| Bandit Security Scan | Working |
| Code Optimization | Working |
| Streamlit Dashboard | Working |
| JSON Report Export | Working |
| Integration Tests | Passed |

## 🔮 Future Improvements

- Support for additional programming languages.
- AI-powered code review.
- Automated code suggestions.
- Advanced security analysis.

## 👨‍💻 Author

**Vignesh U.**

GitHub: [@21vicky](https://github.com/21vicky)

---

⭐ If you find this project useful, consider giving it a star.