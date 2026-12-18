<div align="center">

<img src="assets/banner.svg" alt="CodeGuardian-AI" width="100%"/>

<a href="https://github.com/21vicky/CodeGuardian-AI">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3000&pause=1000&color=00E5A0&center=true&vCenter=true&width=700&height=45&lines=Scan+your+Python+code+in+seconds;Catch+security+vulnerabilities+early;Spot+inefficient+patterns+and+fix+them;Export+clean+JSON+reports" alt="Typing animation" />
</a>

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Bandit-Security-ff5c7a?style=for-the-badge" alt="Bandit"/>
  <img src="https://img.shields.io/badge/Pylint-Quality-a78bfa?style=for-the-badge" alt="Pylint"/>
  <img src="https://img.shields.io/badge/Tests-Passing-00e5a0?style=for-the-badge" alt="Tests"/>
</p>

<p>
  <a href="#-features">Features</a> •
  <a href="#-how-it-works">How it works</a> •
  <a href="#-quick-start">Quick start</a> •
  <a href="#-screenshots">Screenshots</a> •
  <a href="#-testing">Testing</a> •
  <a href="#-roadmap">Roadmap</a>
</p>

</div>

---

## 🎯 About

**CodeGuardian-AI** is a Python static code analysis tool that detects code quality issues, potential security vulnerabilities and optimization opportunities, all from one interactive dashboard. Paste your code, hit analyze, and get findings in seconds.

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 🧠 | **Code Analysis** | Python AST analysis plus Pylint integration for quality and style findings |
| 🔐 | **Security Scanner** | Detects potential vulnerabilities using Bandit |
| ⚡ | **Code Optimizer** | Identifies inefficient coding patterns and suggests improvements |
| 📊 | **Dashboard** | Interactive Streamlit interface with Plotly charts |
| 📁 | **Reports** | Download analysis results in JSON format |

### 🔎 Typical things it catches

| Engine | Example issue types |
|---|---|
| 🧠 AST / Pylint | Unused variables, naming and style problems, code smells |
| 🔐 Bandit | Use of `eval()`, hardcoded passwords, unsafe subprocess calls |
| ⚡ Optimizer | Inefficient loops and other slow coding patterns |

## 🔄 How it works

<div align="center">
  <img src="assets/flow.svg" alt="CodeGuardian-AI pipeline" width="100%"/>
</div>

> Your code is sent through three engines in parallel. Their findings are merged into one dashboard and can be exported as a JSON report.

## 🛠️ Tech Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/AST-Python_stdlib-306998?style=flat-square"/>
  <img src="https://img.shields.io/badge/Pylint-a78bfa?style=flat-square"/>
  <img src="https://img.shields.io/badge/Bandit-ff5c7a?style=flat-square"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white"/>
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white"/>
</p>

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/21vicky/CodeGuardian-AI.git
cd CodeGuardian-AI

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install and run
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually `http://localhost:8501`).

## 📸 Screenshots

<table>
  <tr>
    <td align="center"><b>📊 Dashboard</b><br/><img src="screenshots/dashboard.png" alt="Dashboard"/></td>
    <td align="center"><b>🧠 Code Analysis</b><br/><img src="screenshots/code-analysis.png" alt="Code Analysis"/></td>
  </tr>
  <tr>
    <td align="center"><b>🔐 Security Analysis</b><br/><img src="screenshots/security-analysis.png" alt="Security Analysis"/></td>
    <td align="center"><b>⚡ Optimization Suggestions</b><br/><img src="screenshots/optimization.png" alt="Optimization"/></td>
  </tr>
</table>

## 📂 Project Structure

<details>
<summary><b>Click to expand</b></summary>

```text
CodeGuardian-AI/
│
├── app.py                  # Streamlit dashboard
├── test_analyzer.py
├── test_security.py
├── test_optimizer.py
├── test_integration.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── analyzer.py         # AST + Pylint
│   ├── security.py         # Bandit scanner
│   └── optimizer.py        # Optimization engine
│
├── assets/                 # README banner and pipeline animation
├── samples/
├── reports/
├── screenshots/
└── .gitignore
```

</details>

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

**Integration testing results**

| Test | Status |
|---|---|
| Clean Code Test | ✅ PASSED |
| Security Test | ✅ PASSED |
| Optimization Test | ✅ PASSED |
| AST Integration | ✅ PASSED |
| Pylint Integration | ✅ PASSED |
| Bandit Integration | ✅ PASSED |

## 📊 Evaluation

| Component | Result |
|---|---|
| AST Analysis | ✅ Working |
| Pylint Integration | ✅ Working |
| Bandit Security Scan | ✅ Working |
| Code Optimization | ✅ Working |
| Streamlit Dashboard | ✅ Working |
| JSON Report Export | ✅ Working |
| Integration Tests | ✅ Passed |

## 🔮 Roadmap

- [ ] Support for additional programming languages
- [ ] AI-powered code review
- [ ] Automated code suggestions
- [ ] Advanced security analysis

## 👨‍💻 Author

<table>
  <tr>
    <td>
      <b>Vignesh U</b><br/>
      Full Stack Developer & Data Analyst<br/><br/>
      <a href="https://github.com/21vicky"><img src="https://img.shields.io/badge/GitHub-21vicky-181717?style=flat-square&logo=github"/></a>
      <a href="https://linkedin.com/in/vignesh1121"><img src="https://img.shields.io/badge/LinkedIn-vignesh1121-0A66C2?style=flat-square&logo=linkedin&logoColor=white"/></a>
    </td>
  </tr>
</table>

<div align="center">

⭐ **If you find this project useful, consider giving it a star!** ⭐

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00e5a0,100:38bdf8&height=100&section=footer" width="100%" alt=""/>

</div>