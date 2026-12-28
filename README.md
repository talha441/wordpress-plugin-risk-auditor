# 🧩 WordPress Plugin Risk Auditor

Scan a WordPress plugin ZIP you are about to install for risky PHP patterns: eval, shell execution, remote file inclusion, obfuscation and missing nonce/capability hints.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Copyright](https://img.shields.io/badge/Copyright-All%20Rights%20Reserved-red?style=for-the-badge) ![Bangladesh](https://img.shields.io/badge/Made%20for-Bangladesh-006A4E?style=for-the-badge)

## 💡 Why this tool
Built for a real, urgent Bangladesh online-safety problem, combining Bengali/English signals in one offline-first CLI. Heuristic guidance — always verify through official channels.

## 🚀 Usage
```bash
python wpaudit.py plugin.zip
```

## 🧪 Tests
```bash
python -m unittest discover -s tests -v
```

Made by **Abu Talha — Cyber Solution BD** · https://github.com/talha441


## 📘 Run Guide / চালানোর গাইডলাইন

### Requirements
- Python 3.10 or newer
- No extra packages to install (standard library only)

### Step 1 — Download
Click **Code → Download ZIP** on GitHub, then unzip the folder. Or clone:
```bash
git clone <this-repository-url>
cd <repository-folder>
```

### Step 2 — Run
Use the exact command in the **Usage** section above. On Windows use `python`, on Mac/Linux/Termux use `python3` if `python` does not work.

### Step 3 — Test (optional, proves it works)
```bash
python -m unittest discover -s tests -v
```
All tests should show **OK**.

### Troubleshooting
- **Python not found:** install Python from python.org and tick “Add Python to PATH”.
- **Permission error:** run from your own user folder, not a system folder.
- **Network tools:** check internet connection and that the website/API is online.
- **Safety:** only scan/test your own website, app, files or systems you have written permission to test.

### সাহায্য
সমস্যা হলে GitHub-এ Issue খুলুন: https://github.com/talha441

## © Copyright
Copyright © 2026 Abu Talha — Cyber Solution BD. **All Rights Reserved.** Copying, reusing, modifying, distributing or selling this code without written permission is prohibited.
