import os.path
from os import R_OK

from PdfParser import PdfParser
from TextToSpeech import TextToSpeech

has_file = False
file_path: str | None = None
while not has_file:
    file_path = input("Enter the path to the PDF you want read: ")
    if not file_path.lower().endswith('.pdf'):
        print("You must enter the path to a PDF.")
    elif os.access(file_path, R_OK):
        has_file = True
    else:
        print("File is cannot be found or is inaccessible. Please try again.")

pdf_parser = PdfParser(file_path)
text_to_speech = TextToSpeech()
while next_page := pdf_parser.get_next_page():
    text_to_speech.create_audio(next_page, f"page_{pdf_parser.current_page}")