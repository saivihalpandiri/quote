import os
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
from pypdf import PdfReader, PdfWriter
import uuid

class PDFService:
    def __init__(self, templates_dir: str = "templates", static_dir: str = "static"):
        self.env = Environment(loader=FileSystemLoader(templates_dir))
        self.static_dir = static_dir
        self.templates_dir = templates_dir
        
        # Ensure static exists
        os.makedirs(self.static_dir, exist_ok=True)
        # Check master_static.pdf
        self.master_pdf = os.path.join(self.static_dir, "master_static.pdf")
        if not os.path.exists(self.master_pdf):
            # Create a dummy static PDF for demonstration
            HTML(string="<h1>Solar Intro</h1><h2>Terms & Conditions</h2><p>Static Master Content.</p>").write_pdf(self.master_pdf)
            
        self.output_dir = "static/quotes"
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_quote_pdf(self, quote_data: dict, quote_number: str) -> str:
        template = self.env.get_template("dynamic.html")
        html_out = template.render(quote=quote_data)
        
        dynamic_pdf_path = os.path.join(self.output_dir, f"{quote_number}_dynamic_{uuid.uuid4().hex[:6]}.pdf")
        
        # Generate dynamic PDF
        HTML(string=html_out).write_pdf(dynamic_pdf_path)
        
        # Merge with master_static.pdf
        final_pdf_path = os.path.join(self.output_dir, f"{quote_number}.pdf")
        merger = PdfWriter()
        
        # Append dynamic first (Cover, etc - according to spec) or append static depending on design.
        # Flow: "Merge dynamic.pdf + master_static.pdf"
        merger.append(dynamic_pdf_path)
        merger.append(self.master_pdf)
        
        with open(final_pdf_path, "wb") as f_out:
            merger.write(f_out)
        
        # Cleanup dynamic
        if os.path.exists(dynamic_pdf_path):
            os.remove(dynamic_pdf_path)
            
        return final_pdf_path

pdf_service = PDFService()
