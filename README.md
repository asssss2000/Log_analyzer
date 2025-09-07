# 🔍 Simple Security Log Analyzer

A lightweight Python-based tool for **detecting suspicious login attempts** in system logs. Designed to demonstrate **security analysis skills** and **hands-on threat detection** for cybersecurity job applications.

> 🎯 Perfect for **SOC Analyst**, **Junior Cybersecurity Engineer**, or **Network Security** roles  
> 💻 Runs on **Windows, Linux, macOS** — no complex setup  
> 📦 Minimal dependencies — only Python 3 required

---

## 🚀 Overview

This project simulates real-world log analysis by:
- Parsing SSH authentication logs (`auth.log`)
- Detecting **brute force attacks** based on failed login patterns
- Reporting **suspicious IPs** and successful access attempts
- Outputting a clear, actionable security report

It shows the ability to **think like a security analyst** — not just write code, but understand attack behavior and extract insights from logs.

---

## 📊 Example Output

When analyzing a simulated log file, the tool produces:
🔐 Security Log Analysis Report 

✅ Successful Logins: 2 

    Successful login from 192.168.1.100
    Successful login from 192.168.1.101
     

🚨 Suspicious IPs Detected: 1 

    203.45.67.89: 18 failed attempts (possible brute force attack)


This demonstrates **pattern recognition**, **threat detection**, and **clear reporting** — core skills in any security role.

---

## ⚙️ How It Works

The script:
1. Reads the log file line by line
2. Uses **regular expressions** to extract IP addresses from failed and successful login attempts
3. Counts failed attempts per IP
4. Flags IPs with **more than 5 failed attempts** as suspicious
5. Prints a structured report

Built with:
- Python 3
- `re` (regex)
- `collections.defaultdict`
- No external libraries required

---

## 🧪 Sample Log Data

The included `auth.log` file contains realistic simulation of SSH login activity:
- Normal user logins
- Multiple failed attempts from a single IP (brute force simulation)
- Timestamps and service identifiers

You can easily extend it with real log snippets (after anonymizing IPs).

---

## ▶️ How to Run

### 1. Prerequisites
- [Python 3](https://www.python.org/downloads/) installed

### 2. Clone or download the project
```bash
git clone https://github.com/asssss2000/Log_analyzer.git
cd simple-log-analyzer


💼 Why This Project? 

This project was created to demonstrate analytical and security thinking — not just coding ability. 

It proves I can: 

    Analyze real security data (logs)
    Identify attack patterns (e.g., brute force)
    Automate detection with simple, readable code
    Report findings clearly and professionally
     

These are exactly the skills expected in SOC, incident response, and network security roles. 

Even though it's simple, it reflects how real analysts work every day: read logs → spot anomalies → report threats. 

📂 Project Structure

simple-log-analyzer/
├── auth.log           # Simulated SSH authentication log
├── log_analyzer.py    # Main analysis script
└── README.md          # This file