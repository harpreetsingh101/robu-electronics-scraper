import os
import requests
import pdfplumber


def download_pdf(pdf_url, sku):
    """
    Download PDF from URL and save it locally.
    """

    # Skip if no PDF URL
    if not pdf_url:
        print("❌ No PDF URL found.")
        return None

    # Create folder if it doesn't exist
    folder = "downloads/pdfs"
    os.makedirs(folder, exist_ok=True)

    # PDF file path
    pdf_path = os.path.join(folder, f"{sku}.pdf")

    try:
        response = requests.get(pdf_url)

        if response.status_code == 200:

            with open(pdf_path, "wb") as file:
                file.write(response.content)

            print(f"✅ PDF saved to {pdf_path}")

            return pdf_path

        else:
            print("❌ Failed to download PDF")
            return None

    except Exception as e:
        print("❌ Error downloading PDF:", e)
        return None


def extract_pdf_text(pdf_path):
    """
    Extract text from a downloaded PDF.
    """

    if not pdf_path:
        return ""

    text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        print("\n✅ PDF text extracted successfully.")

        return text

    except Exception as e:
        print("❌ Error reading PDF:", e)
        return ""