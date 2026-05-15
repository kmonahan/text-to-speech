import pypdfium2 as pdfium


class PdfParser:
    def __init__(self, file_path):
        self.file_path = file_path
        self.pdf = pdfium.PdfDocument(self.file_path)
        self.current_page = 0
        self.total_pages = len(self.pdf)

    def get_next_page(self):
        if self.current_page < self.total_pages:
            page = self.pdf[self.current_page]
            self.current_page += 1
            txtpage = page.get_textpage()
            text = txtpage.get_text_bounded()
            return text
        return False
