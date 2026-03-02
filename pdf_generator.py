
import pdfkit
import os

config = pdfkit.configuration(
    wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
)

def html_to_pdf(html_path, pdf_path):
    try:
        abs_path = os.path.abspath(html_path)

        pdfkit.from_file(abs_path, pdf_path, configuration=config)

        print(f"✅ PDF successfully created at: {pdf_path}")

    except Exception as e:
        print(f"❌ PDF generation failed: {e}")
        raise
