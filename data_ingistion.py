import json #to read the json file
import xml.etree.ElementTree as ET # To read XML files
from PyPDF2 import PdfReader
from docx import Document

class DataIngestion:

    @staticmethod
    def read_pdf(file):
        pdf = PdfReader(file)
        text = ""

        for page in pdf.pages:
            text += page.extract_text()
        return text


    @staticmethod
    def read_txt(file):
        return file.read().decode("utf-8")

    @staticmethod
    def read_docx(file):
        doc = Document(file)

        return "\n".join(
            [para.text for para in doc.paragraphs]
        )

    @staticmethod
    def read_json(file):
        data = json.load(file)
        return json.dumps(data, indent = 2)


    @staticmethod
    def read_xml(file):
        tree = ET.parse(file)
        root = tree.getroot()
        return ET.tostring(root, encoding = 'unicode', method = 'xml')

    # loading files

    @staticmethod
    def load(file):

        name = file.name.lower()

        if name.endswith(".pdf"):
            return DataIngestion.read_pdf(file)

        if name.endswith(".txt"):
            return DataIngestion.read_txt(file)

        if name.endswith(".docx"):
            return DataIngestion.read_docx(file)

        if name.endswith(".json"):
            return DataIngestion.read_json(file)

        if name.endswith(".xml"):
            return DataIngestion.read_xml(file)

        else:
            return "supported file formats are pdf, txt, docx, json, xml"