# 📄 PDF Translator SaaS

A Flask-based web application that extracts text from image-based PDFs using OCR, translates the content to multiple languages, and outputs a formatted Word document (.docx).

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-3.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- 🖼️ **OCR Support** — Extracts text from scanned/image-based PDFs
- 🌐 **100+ Languages** — Translate to Arabic, Spanish, French, German, Chinese, and more
- 📊 **Real-time Progress** — Live progress bar with page-by-page tracking
- 💾 **Persistent Storage** — SQLite database saves all jobs and history
- 🔄 **Retry Failed Jobs** — Restart failed translations with one click
- 🗑️ **Job Management** — Delete old jobs and files to free space
- 📱 **Responsive UI** — Clean, modern interface that works on all devices

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
  - [Windows](#windows)
  - [macOS](#macos)
  - [Linux](#linux)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Usage Guide](#usage-guide)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

---

## 🔧 Prerequisites

Before installing, ensure you have the following:

| Requirement | Version | Download Link |
|-------------|---------|---------------|
| **Python** | 3.10 - 3.12 | [python.org](https://www.python.org/downloads/) |
| **Tesseract OCR** | Latest | [GitHub Releases](https://github.com/UB-Mannheim/tesseract/wiki) |
| **Poppler** | Latest | [GitHub Releases](https://github.com/oschwartz10612/poppler-windows/releases) |
| **Git** | Latest | [git-scm.com](https://git-scm.com/downloads) |

> ⚠️ **Important**: Python 3.14 is NOT supported yet. Use Python 3.10, 3.11, or 3.12.

---

## 🚀 Installation

### Windows

#### Step 1: Install Python 3.12

1. Download Python 3.12 from [python.org](https://www.python.org/downloads/release/python-3127/)
2. Run the installer
3. **Check "Add Python to PATH"** during installation
4. Verify: `python --version` → `Python 3.12.x`

#### Step 2: Install Tesseract OCR

1. Download installer from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
2. Run `tesseract-ocr-w64-setup-5.5.0.exe`
3. Install to: `C:\Program Files\Tesseract-OCR`
4. **Check "Additional language data"** → Select **Arabic** if needed

Verify installation:
```powershell
C:\Program Files\Tesseract-OCR\tesseract.exe --version
```

#### Step 3: Install Poppler

1. Download from [oschwartz10612/poppler-windows](https://github.com/oschwartz10612/poppler-windows/releases)
2. Extract `Release-24.08.0-0.zip` to `C:\poppler`
3. Verify: `C:\poppler\Library\bin\pdftoppm.exe` exists

#### Step 4: Clone and Setup Project

```powershell
# Clone repository
git clone https://github.com/aliahmad1967/PDFtoArabicSaaS.git
cd PDFtoArabicSaaS

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

#### Step 5: Verify Setup

```powershell
python -c "import flask; print('Flask:', flask.__version__)"
python -c "import PIL; print('Pillow:', PIL.__version__)"
python -c "import pytesseract; print('pytesseract: OK')"
python -c "from pdf2image import convert_from_path; print('pdf2image: OK')"
python -c "from deep_translator import GoogleTranslator; print('deep-translator: OK')"
python -c "from docx import Document; print('python-docx: OK')"
```

---

### macOS

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python@3.12
brew install tesseract
brew install tesseract-lang
brew install poppler

# Clone repository
git clone https://github.com/aliahmad1967/PDFtoArabicSaaS.git
cd PDFtoArabicSaaS

# Create virtual environment
python3.12 -m venv venv
source venv/bin/activate

# Install Python packages
pip install --upgrade pip
pip install -r requirements.txt
```

Update paths in `app.py`:
```python
POPPLER_PATH = "/usr/local/bin"  # or "/opt/homebrew/bin" for Apple Silicon
TESSERACT_CMD = "/usr/local/bin/tesseract"  # or "/opt/homebrew/bin/tesseract"
```

---

### Linux (Ubuntu/Debian)

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install -y python3.12 python3.12-venv python3-pip
sudo apt-get install -y tesseract-ocr tesseract-ocr-ara
sudo apt-get install -y poppler-utils

# Clone repository
git clone https://github.com/aliahmad1967/PDFtoArabicSaaS.git
cd PDFtoArabicSaaS

# Create virtual environment
python3.12 -m venv venv
source venv/bin/activate

# Install Python packages
pip install --upgrade pip
pip install -r requirements.txt
```

Update paths in `app.py`:
```python
POPPLER_PATH = "/usr/bin"
TESSERACT_CMD = "/usr/bin/tesseract"
```

---

## ⚙️ Configuration

### Edit `app.py` Paths

Open `app.py` and update these paths to match your system:

```python
# Windows (Default)
POPPLER_PATH = r"C:\poppler\Library\bin"
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# macOS
POPPLER_PATH = "/usr/local/bin"
TESSERACT_CMD = "/usr/local/bin/tesseract"

# Linux
POPPLER_PATH = "/usr/bin"
TESSERACT_CMD = "/usr/bin/tesseract"
```

### Optional Settings

| Setting | Default | Description |
|---------|---------|-------------|
| `DEFAULT_DPI` | `200` | Image quality for OCR (150=fast, 300=high) |
| `MAX_CONTENT_LENGTH` | `500MB` | Maximum upload file size |
| `SECRET_KEY` | Change in production | Flask session security key |
| `SQLALCHEMY_DATABASE_URI` | `sqlite:///instance/app.db` | Database location |

---

## ▶️ Running the Application

### Development Mode

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Run the application
python app.py
```

The server will start on **http://localhost:5001**

Console output:
```
============================================================
🚀 PDF Translator SaaS
============================================================
📁 Project: D:\PDFtoArabicSaaS
🗄️  Database: D:\PDFtoArabicSaaS\instance\app.db
📄 Templates: D:\PDFtoArabicSaaS\templates
📤 Uploads: D:\PDFtoArabicSaaS\uploads
📥 Outputs: D:\PDFtoArabicSaaS\outputs
🌐 Server: http://localhost:5001
============================================================
```

### Custom Port

```bash
python app.py 8080  # Runs on port 8080
```

### Production Mode

For production deployment, use Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5001 app:app
```

---

## 📖 Usage Guide

### 1. Upload a PDF

1. Open **http://localhost:5001** in your browser
2. Click "Select PDF File" and choose your PDF
3. Select target language (default: Arabic)
4. Choose image quality:
   - **Fast (150 DPI)** — Quick processing, lower accuracy
   - **Balanced (200 DPI)** — Recommended default
   - **High Quality (300 DPI)** — Best accuracy, slower
5. Click **🚀 Start Translation**

### 2. Monitor Progress

- Real-time progress bar shows page-by-page status
- Status updates: `queued` → `converting` → `processing` → `completed`
- Do not close the page during processing

### 3. Download Result

- When complete, click **⬇️ Download Translated File**
- File format: `.docx` (Microsoft Word)
- For Arabic: Open in Word → Select all → Home → Paragraph → Right-to-Left

### 4. View All Jobs

Navigate to **http://localhost:5001/jobs** to see:
- All past and current jobs
- Status, progress, and timestamps
- Retry failed jobs
- Delete old jobs to free space

---

## 📁 Project Structure

```
PDFtoArabicSaaS/
├── app.py                  # Main Flask application
├── config.py               # Configuration settings
├── database.py             # Database initialization
├── models.py               # SQLAlchemy models
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── uploads/               # Uploaded PDF files (auto-created)
├── outputs/               # Translated .docx files (auto-created)
├── instance/
│   └── app.db             # SQLite database (auto-created)
├── templates/              # HTML templates
│   ├── upload.html        # Upload page
│   ├── processing.html    # Progress tracking
│   ├── download.html      # Download page
│   └── jobs.html          # Admin jobs list
└── static/                # CSS, JS, images (auto-created)
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Upload page |
| `/upload` | POST | Submit PDF for translation |
| `/status/<job_id>` | GET | View job status page |
| `/api/status/<job_id>` | GET | JSON API for live progress |
| `/download/<job_id>` | GET | Download translated file |
| `/jobs` | GET | List all jobs (admin) |
| `/delete/<job_id>` | POST | Delete job and files |
| `/retry/<job_id>` | POST | Retry failed job |

### API Example

```bash
# Check job status via API
curl http://localhost:5001/api/status/a1b2c3d4
```

Response:
```json
{
  "id": "a1b2c3d4",
  "status": "processing",
  "message": "Processing page 15/100...",
  "total_pages": 100,
  "current_page": 15,
  "progress_percent": 15.0,
  "target_language": "ar",
  "created_at": "2026-06-14 10:30:00"
}
```

---

## 🐛 Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'flask'`

**Cause**: Virtual environment not activated or packages not installed.

**Fix**:
```bash
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
```

---

### Issue: `TesseractNotFoundError`

**Cause**: Tesseract OCR not installed or path incorrect.

**Fix**:
1. Install Tesseract from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki)
2. Update `TESSERACT_CMD` in `app.py`:
```python
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

### Issue: `Unable to get page count. Is poppler installed?`

**Cause**: Poppler not installed or path incorrect.

**Fix**:
1. Download Poppler from [releases](https://github.com/oschwartz10612/poppler-windows/releases)
2. Extract to `C:\poppler`
3. Update `POPPLER_PATH` in `app.py`:
```python
POPPLER_PATH = r"C:\poppler\Library\bin"
```

---

### Issue: `Failed building wheel for Pillow`

**Cause**: Python 3.14 not supported by Pillow 10.4.0.

**Fix**: Downgrade to Python 3.12:
```bash
# Delete old venv
rmdir /s /q venv

# Create with Python 3.12
py -3.12 -m venv venv
venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

---

### Issue: Port already in use

**Fix**: Change port:
```bash
python app.py 5002  # Use port 5002
```

Or edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5002)
```

---

### Issue: Blank page in browser

**Cause**: Templates folder not found.

**Fix**: Ensure `templates/` folder exists in project root with all HTML files.

---

### Issue: Translation is slow

**Solutions**:
1. Use lower DPI (150 instead of 300)
2. Process fewer pages at a time
3. Use a machine with more RAM
4. Close other applications

---

## 🖼️ Screenshots

### Upload Page
![Upload](https://via.placeholder.com/600x400/667eea/ffffff?text=Upload+Page)

### Processing
![Processing](https://via.placeholder.com/600x400/764ba2/ffffff?text=Processing+Page)

### Download
![Download](https://via.placeholder.com/600x400/00b894/ffffff?text=Download+Page)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- [Flask](https://flask.palletsprojects.com/) — Web framework
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) — OCR engine
- [Poppler](https://poppler.freedesktop.org/) — PDF rendering
- [Deep Translator](https://github.com/nidhaloff/deep-translator) — Translation API
- [python-docx](https://python-docx.readthedocs.io/) — Word document generation

---

## 📧 Support

For issues and questions, please open an issue on [GitHub](https://github.com/aliahmad1967/PDFtoArabicSaaS/issues).

---

**Made with ❤️ by aliahmad1967**
"# PDFtoArabicTranslation" 
