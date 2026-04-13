# 📝 Google Forms Automation (Selenium)

Automates filling and optionally submitting multiple Google Forms using Python and Selenium with an existing logged-in Chrome session.

---

## 🚀 Features

* ✅ Automates multiple Google Form links in sequence
* ✅ Uses existing Chrome session (no login automation required)
* ✅ Supports:

  * Radio buttons (via fixed IDs)
  * Multi-page forms
  * Text input fields
* ✅ Optional form submission toggle
* ✅ Clear form + confirm support
* ✅ Stable execution with delays

---

## ⚙️ Requirements

* Python 3.8+
* Google Chrome
* ChromeDriver (matching your Chrome version)
* Selenium

---

## 🐍 Virtual Environment (Recommended)

Using a virtual environment keeps dependencies isolated and avoids conflicts with your system Python.

### 1. Create Virtual Environment

```bash
python -m venv venv
```

---

### 2. Activate Virtual Environment

#### 🪟 Windows

```bash
venv\Scripts\activate
```

#### 🐧 Linux / 🍎 macOS

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install selenium
```

---

### 4. (Optional) Save Dependencies

```bash
pip freeze > requirements.txt
```

Install later using:

```bash
pip install -r requirements.txt
```

---

### 5. Deactivate Environment

```bash
deactivate
```

---

## 🔧 Setup

### 1. Start Chrome in Debug Mode

Run this command:

```bash
chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\selenium-profile"
```

Then:

* Open Chrome
* Log into your Google account manually

---

### 2. Run the Script

```bash
python main.py
```

---

## 📂 Project Structure

```
.
├── main.py        # Main automation script
├── requirements.txt (optional)
└── README.md      # Project documentation
```

---

## 🧠 How It Works

* Connects to an existing Chrome session via remote debugging
* Iterates through predefined Google Form URLs
* Clicks elements using fixed selectors (`i15`, `i32`, etc.)
* Navigates pages using "Next" button
* Fills text responses
* Optionally submits the form

---

## 🔁 Configuration

### Form URLs

Update this list in your script:

```python
FORM_URLS = [
    "your_form_link_here"
]
```

---

### Enable / Disable Submit

```python
SUBMIT_ENABLED = False  # Set True to enable submission
```

---

## ⚠️ Important Notes

* This script relies on **fixed element IDs** (`i15`, `i32`, etc.)
* It only works if forms share the **same structure**
* Google Forms may block excessive automation
* Use responsibly and only where permitted

---

## ❗ Limitations

* ❌ Not dynamic (IDs are hardcoded)
* ❌ May break if form structure changes
* ❌ No validation handling for required fields
* ❌ No CAPTCHA bypass

---

## 🛠️ Future Improvements

* Dynamic question detection
* Smart answer mapping
* Playwright-based stealth automation
* Retry and error recovery system

---

## 📌 Disclaimer

This project is intended for **educational and testing purposes only**.
Do not use it to abuse or manipulate data collection systems.

---

## 👨‍💻 Author

Developed using Python + Selenium for automation learning and experimentation.
