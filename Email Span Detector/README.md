# 🛡️ Gmail Spam Detector AI

Intelligent web-based spam detector that scans Gmail inbox using machine learning with real-time progress visualization.

## ✨ Features

- 🔍 Real-time email scanning with live progress
- 🤖 ML-based spam detection + keyword dataset (100+ indicators)
- 🏷️ Shows detected spam keywords and categories
- 🗑️ Delete individual spam or all spam at once
- 🔄 Scan multiple batches (50 emails per scan)
- ⚠️ Confirmation before deleting spam
- 🔐 Secure login with Gmail App Password
- 🎨 Modern, responsive UI

## 🚀 Quick Start

### Running in VS Code (Visual Studio Code)

1. **Open project folder** in VS Code
2. **Open terminal** (`` Ctrl+` ``)
3. **Install dependencies:**
   ```bash
   pip install flask imaplib-utf7 joblib pandas scikit-learn
   ```
4. **Run application:**
   ```bash
   python app_enhanced.py
   ```
5. **Open browser:** http://127.0.0.1:5000

📖 **Detailed VS Code guide:** See `VS_CODE_SETUP.md`

### Running from Command Line

### 1. Install Dependencies

```bash
pip install flask imaplib-utf7 joblib pandas scikit-learn
```

### 2. Get Gmail App Password

**Important:** You need a Gmail App Password (not your regular password)

1. Go to [Google Account Security](https://myaccount.google.com/security)
2. Enable "2-Step Verification"
3. Go to [App Passwords](https://myaccount.google.com/apppasswords)
4. Select "Mail" → Generate
5. Copy the 16-character password

### 3. Run Application

```bash
start_app.bat
```

Or manually:
```bash
python app_enhanced.py
```

### 4. Login & Scan

1. Open: http://127.0.0.1:5000
2. Enter Gmail address and App Password
3. Click "Login & Start Scanning"
4. Review spam emails with detected keywords
5. Options:
   - Delete individual spam emails
   - Click "Delete All Spam" to remove all at once
   - Click "Scan Next 50 Emails" for more batches

## 📁 Project Structure

```
├── app_enhanced.py              # Main Flask application
├── templates/
│   ├── login.html              # Login page
│   └── dashboard_enhanced.html # Dashboard with scanning
├── spam_dataset.csv            # Spam keywords database
├── spam_model.pkl              # Trained ML model
├── vectorizer.pkl              # Text vectorizer
├── start_app.bat               # Quick start script
└── README.md                   # This file
```

## 🎯 How It Works

**Dual-layer detection:**
1. ML Model (70%) - Analyzes email patterns
2. Keyword Dataset (30%) - 100+ spam indicators

**Combined score ≥ 50% = Spam**

## 🔒 Security

- Uses Gmail App Passwords (not regular password)
- All processing is local
- No data sent to external servers
- Session-based authentication

## 🛠️ Troubleshooting

### "Application-specific password required"
You're using regular password. Use App Password from Google Account Security.

### "IMAP access disabled"
Enable IMAP in Gmail Settings → Forwarding and POP/IMAP.

### "Authentication failed"
- Check email address is correct
- Generate new App Password
- Copy-paste password (don't type)

## 📝 Notes

- Scans up to 50 recent emails
- Deleted emails go to trash (recoverable)
- Shows spam keywords and categories
- Real-time progress updates

---

Made with ❤️ for safer email management
