# 🛡️ Sentinel FIM

A lightweight **File Integrity Monitoring (FIM)** tool written in Python.

Sentinel FIM creates a secure baseline of file hashes using **SHA-256** and continuously scans directories to detect:

- ✅ Added files
- ✅ Modified files
- ✅ Deleted files

This project demonstrates practical cybersecurity concepts including integrity monitoring, hashing, automation, and secure file verification.

---

# 🚀 Features

- SHA-256 file hashing
- Baseline creation
- Detect added files
- Detect modified files
- Detect deleted files
- JSON baseline storage
- Command-line interface
- Automated scanning
- Cross-platform Python implementation

---

# 📂 Project Structure

```text
Sentinel-FIM/
│
├── sentinel_fim/
│   ├── cli.py
│   ├── scanner.py
│   ├── storage.py
│   ├── diff.py
│   └── models.py
│
├── tests/
├── README.md
├── requirements.txt
├── LICENSE
└── baseline.json
```

# ⚙️ Installation

```bash
git clone https://github.com/casper-bolt/Sentinel-FIM.git

cd Sentinel-FIM

pip install -r requirements.txt
```

---

# ▶️ Usage

Create a baseline:

```bash
python -m sentinel_fim create ./folder
```

Scan for changes:

```bash
python -m sentinel_fim scan ./folder
```

---

# 🔐 Technologies

- Python
- SHA-256
- JSON
- File System Monitoring

---

# 📚 What I Learned

This project helped me understand:

- Cryptographic hashing
- File Integrity Monitoring
- JSON storage
- Python package structure
- CLI application development
- Git
- GitHub
- Secure file verification

---

# 🔮 Future Improvements

- Real-time monitoring
- Email alerts
- Logging
- Configuration files
- GUI version
- Scheduled scans

---

# 📄 License

This project is released under the MIT License.
