# 🚀 How to Run in VS Code (Visual Studio Code)

## Prerequisites

1. **VS Code installed** - [Download here](https://code.visualstudio.com/)
2. **Python installed** - [Download here](https://www.python.org/downloads/)
3. **Git Bash or PowerShell** (comes with Windows)

---

## Step-by-Step Setup

### Step 1: Open Project in VS Code

1. Open VS Code
2. Click `File` → `Open Folder`
3. Navigate to your project folder: `D:\PyProject`
4. Click `Select Folder`

### Step 2: Install Python Extension

1. Click the Extensions icon (left sidebar) or press `Ctrl+Shift+X`
2. Search for "Python"
3. Install the official Python extension by Microsoft
4. Restart VS Code if prompted

### Step 3: Select Python Interpreter

1. Press `Ctrl+Shift+P` to open Command Palette
2. Type: `Python: Select Interpreter`
3. Select your Python installation (e.g., `Python 3.14` or `Python 3.12`)

### Step 4: Open Terminal in VS Code

1. Press `` Ctrl+` `` (backtick) or
2. Click `Terminal` → `New Terminal` from menu
3. You should see a terminal at the bottom

### Step 5: Install Dependencies

In the VS Code terminal, run:

```bash
pip install flask imaplib-utf7 joblib pandas scikit-learn
```

Wait for installation to complete.

### Step 6: Run the Application

**Option 1: Using Terminal**
```bash
python app_enhanced.py
```

**Option 2: Using Batch File**
```bash
start_app.bat
```

**Option 3: Using VS Code Run Button**
1. Open `app_enhanced.py`
2. Click the ▶️ (Run) button in top-right corner
3. Or press `F5`

### Step 7: Open in Browser

1. Look for this message in terminal:
   ```
   * Running on http://127.0.0.1:5000
   ```

2. **Ctrl+Click** on the URL in VS Code terminal, or

3. Open browser manually and go to: `http://127.0.0.1:5000`

---

## VS Code Features to Use

### 1. Integrated Terminal
- Press `` Ctrl+` `` to toggle terminal
- Run commands without leaving VS Code
- Multiple terminals: Click `+` icon

### 2. File Explorer
- Left sidebar shows all project files
- Click files to open
- Right-click for options

### 3. Search
- Press `Ctrl+Shift+F` to search across all files
- Find and replace code easily

### 4. Debug Mode
1. Click Run & Debug icon (left sidebar)
2. Click "Run and Debug"
3. Select "Python File"
4. Set breakpoints by clicking left of line numbers

### 5. Extensions to Install

**Recommended:**
- Python (Microsoft) - Already installed
- Pylance - Python language server
- Python Debugger - For debugging
- Better Comments - Color-coded comments
- Material Icon Theme - Better file icons

**Optional:**
- HTML CSS Support - For template files
- Auto Rename Tag - For HTML editing
- Prettier - Code formatter

---

## Running the Project

### Method 1: Simple Run (Recommended)

1. Open terminal in VS Code (`` Ctrl+` ``)
2. Type: `python app_enhanced.py`
3. Press Enter
4. Open browser: `http://127.0.0.1:5000`

### Method 2: Using Batch File

1. Open terminal in VS Code
2. Type: `start_app.bat`
3. Press Enter
4. Browser opens automatically

### Method 3: Debug Mode

1. Open `app_enhanced.py`
2. Press `F5`
3. Select "Python File"
4. App runs in debug mode
5. Open browser: `http://127.0.0.1:5000`

---

## Stopping the Application

**In Terminal:**
- Press `Ctrl+C`
- Type `y` if prompted
- Or close the terminal

**In Debug Mode:**
- Click the red square (Stop) button
- Or press `Shift+F5`

---

## Troubleshooting in VS Code

### "Python not found"

**Solution:**
1. Install Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Restart VS Code
4. Try again

### "pip not found"

**Solution:**
```bash
python -m pip install --upgrade pip
```

### "Module not found"

**Solution:**
```bash
pip install flask imaplib-utf7 joblib pandas scikit-learn
```

### Port 5000 already in use

**Solution:**
1. Press `Ctrl+C` in terminal
2. Or kill the process:
   ```bash
   taskkill /F /IM python.exe
   ```
3. Run again

### Terminal not opening

**Solution:**
1. Press `` Ctrl+` ``
2. Or click `Terminal` → `New Terminal`
3. Or press `Ctrl+Shift+P` → Type "Terminal: Create New Terminal"

---

## VS Code Shortcuts

| Action | Shortcut |
|--------|----------|
| Open Terminal | `` Ctrl+` `` |
| Command Palette | `Ctrl+Shift+P` |
| Quick Open File | `Ctrl+P` |
| Search in Files | `Ctrl+Shift+F` |
| Run Python File | `F5` |
| Stop Debugging | `Shift+F5` |
| Toggle Sidebar | `Ctrl+B` |
| Split Editor | `Ctrl+\` |
| Close Editor | `Ctrl+W` |
| Save All | `Ctrl+K S` |

---

## Project Structure in VS Code

```
D:\PyProject/
├── app_enhanced.py              ← Main file (run this)
├── spam_dataset.csv             ← Spam keywords
├── spam_model.pkl               ← ML model
├── vectorizer.pkl               ← Text vectorizer
├── start_app.bat                ← Quick start
├── README.md                    ← Documentation
├── templates/
│   ├── login.html              ← Login page
│   └── dashboard_enhanced.html ← Dashboard
└── static/
    └── style.css               ← Styles
```

---

## Workflow in VS Code

### 1. Start Development

```bash
# Open terminal
Ctrl+`

# Run app
python app_enhanced.py

# Open browser
http://127.0.0.1:5000
```

### 2. Make Changes

1. Edit files in VS Code
2. Save with `Ctrl+S`
3. Flask auto-reloads (debug mode)
4. Refresh browser to see changes

### 3. Stop Development

```bash
# In terminal
Ctrl+C

# Or close terminal
```

---

## Tips for VS Code

### 1. Auto-Save
- `File` → `Auto Save` (toggle on)
- Never lose changes

### 2. Format Code
- Press `Shift+Alt+F`
- Or right-click → Format Document

### 3. Multiple Files
- `Ctrl+\` to split editor
- View multiple files side-by-side

### 4. Terminal History
- Press `↑` arrow in terminal
- Rerun previous commands

### 5. Zen Mode
- Press `Ctrl+K Z`
- Distraction-free coding
- Press `Esc Esc` to exit

---

## Common VS Code Tasks

### View Output
```
Terminal shows:
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Check Errors
- Problems panel shows errors
- Click to jump to error location

### Search Code
- `Ctrl+F` - Find in current file
- `Ctrl+H` - Find and replace
- `Ctrl+Shift+F` - Find in all files

### Git Integration
- Source Control icon (left sidebar)
- Commit changes
- Push to GitHub

---

## Quick Start Checklist

- [ ] VS Code installed
- [ ] Python installed
- [ ] Project folder opened in VS Code
- [ ] Python extension installed
- [ ] Terminal opened (`` Ctrl+` ``)
- [ ] Dependencies installed (`pip install ...`)
- [ ] App running (`python app_enhanced.py`)
- [ ] Browser opened (`http://127.0.0.1:5000`)

---

## Video Tutorial Steps

1. **Open VS Code** → Open folder `D:\PyProject`
2. **Open Terminal** → Press `` Ctrl+` ``
3. **Install packages** → `pip install flask imaplib-utf7 joblib pandas scikit-learn`
4. **Run app** → `python app_enhanced.py`
5. **Open browser** → `http://127.0.0.1:5000`
6. **Login** → Enter Gmail and App Password
7. **Scan** → Click "Start Scanning Emails"
8. **Delete spam** → Review and delete

---

## Need Help?

- Press `F1` in VS Code for help
- Check `README.md` for project info
- View terminal output for errors
- Use `Ctrl+Shift+P` for all commands

---

Happy coding! 🎉
