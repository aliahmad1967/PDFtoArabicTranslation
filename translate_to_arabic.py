"""
PDF to Arabic Translator - All Pages


"D:\PDFtoArabicTranslation\Verywell_Special_-_Multiple_Sclerosis_A_New_Understanding_2026_-_Verywell_Special.pdf"
"""

# ========== HARDCODED PATHS - UPDATE THESE ==========
POPPLER_PATH = r"C:\poppler\Library\bin"
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
PDF_PATH = r"C:\Users\alans\Downloads\The_Economist_-_20th26th_June_2026_-_The_Economist.pdf"
OUTPUT_PATH = r"D:\PDFtoArabicTranslation\MS_Guide_Arabic.docx"
# ====================================================

import os
import warnings
import time
warnings.filterwarnings("ignore", category=UserWarning)

# Set Tesseract path BEFORE importing pytesseract
import pytesseract
pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

from pdf2image import convert_from_path
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

from deep_translator import GoogleTranslator
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


class PDFToArabicTranslator:
    def __init__(self, dpi=300, poppler_path=None):
        self.translator = GoogleTranslator(source='en', target='ar')
        self.dpi = dpi
        self.poppler_path = poppler_path
        self.doc = Document()
        self._setup_arabic_styles()
    
    def _setup_arabic_styles(self):
        style = self.doc.styles['Normal']
        font = style.font
        font.name = 'Arial'
        font.size = Pt(12)
    
    def process_pdf(self, pdf_path, output_path):
        print(f"📄 Converting PDF to images (DPI={self.dpi})...")
        print(f"   Poppler: {self.poppler_path}")
        print(f"   Tesseract: {TESSERACT_CMD}")
        print("⏳ Processing ALL pages. This will take 30-60 minutes for 100 pages...\n")
        
        start_time = time.time()
        
        try:
            # NO end_page - processes all pages
            images = convert_from_path(
                pdf_path,
                dpi=self.dpi,
                poppler_path=self.poppler_path
            )
        except Exception as e:
            print(f"❌ PDF conversion error: {e}")
            return None
        
        total = len(images)
        print(f"✅ Converted {total} pages to images\n")
        
        for i, image in enumerate(images, start=1):
            page_start = time.time()
            print(f"   Page {i}/{total}: OCR...", end=" ")
            
            english_text = pytesseract.image_to_string(image, lang='eng')
            
            if not english_text.strip():
                print("⚠️ No text found")
                continue
            
            print(f"✓ ({len(english_text)} chars) → ", end="")
            
            try:
                arabic_text = self.translator.translate(english_text)
                print(f"Arabic ✓ ({len(arabic_text)} chars)", end=" ")
            except Exception as e:
                print(f"❌ Translation error: {e}")
                arabic_text = english_text
            
            # Show page time
            elapsed = time.time() - page_start
            print(f"[{elapsed:.1f}s]")
            
            self._add_page(i, arabic_text)
        
        # Save
        self.doc.save(output_path)
        
        total_time = time.time() - start_time
        print(f"\n✅ تم الحفظ بنجاح!")
        print(f"   📄 Saved to: {output_path}")
        print(f"   ⏱️  Total time: {total_time/60:.1f} minutes")
        print(f"   📊 Pages processed: {total}")
        return output_path
    
    def _add_page(self, page_num, arabic_text):
        header = self.doc.add_heading(f'الصفحة {page_num}', level=2)
        header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        
        para = self.doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        run = para.add_run(arabic_text)
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        
        self.doc.add_paragraph()
        self.doc.add_paragraph('─' * 50)
        self.doc.add_paragraph()


def verify_setup():
    print("🔍 Verifying setup...\n")
    
    checks = [
        (POPPLER_PATH, "Poppler bin folder"),
        (os.path.join(POPPLER_PATH, "pdftoppm.exe"), "pdftoppm.exe"),
        (TESSERACT_CMD, "tesseract.exe"),
        (PDF_PATH, "PDF file"),
    ]
    
    all_good = True
    for path, name in checks:
        exists = os.path.exists(path)
        status = "✅" if exists else "❌ NOT FOUND"
        print(f"   {status} {name}: {path}")
        if not exists:
            all_good = False
    
    print()
    return all_good


def main():
    if not verify_setup():
        print("❌ Please fix missing paths and try again.")
        return
    
    translator = PDFToArabicTranslator(dpi=300, poppler_path=POPPLER_PATH)
    translator.process_pdf(
        pdf_path=PDF_PATH,
        output_path=OUTPUT_PATH
    )
    
    print("\n" + "="*60)
    print("📌 Open in Microsoft Word")
    print("📌 Select all text (Ctrl+A)")
    print("📌 Home → Paragraph → Right-to-Left for Arabic")
    print("📌 Font: Traditional Arabic or Simplified Arabic for better rendering")


if __name__ == "__main__":
    main()