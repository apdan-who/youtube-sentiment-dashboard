from fpdf import FPDF

def generate_report(summary):

    pdf=FPDF()

    pdf.add_page()

    pdf.set_font("Arial",size=12)

    for line in summary:

        pdf.cell(200,10,txt=line,ln=True)

    pdf.output("sentiment_report.pdf")