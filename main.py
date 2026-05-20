from fpdf import FPDF
import pandas as pd


pdf = FPDF(orientation='P', unit='mm', format='A4')
pdf.set_auto_page_break(auto=False, margin=0)
df = pd.read_csv('topics.csv')

for index, row in df.iterrows():

    pdf.add_page()
    pdf.set_font("Arial", style="B", size=24)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 12, txt=row['Topic'], ln=1, align='L')

    # Set multiple lines
    for i in range(27):
        pdf.set_line_width(0.2)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(10)

    # Footer for main page
    pdf.set_y(-15)
    pdf.set_font('Arial', 'I', 8)
    pdf.cell(0, 10, row['Topic'], 0, 0, 'R')

    for i in range(row["Pages"] - 1):
        pdf.add_page()
        for j in range(27):
            pdf.set_line_width(0.2)
            pdf.line(10, pdf.get_y(), 200, pdf.get_y())
            pdf.ln(10)
        pdf.set_y(-15)
        pdf.set_font('Arial', 'I', 8)
        pdf.cell(0, 10, row['Topic'], 0, 0, 'R')

pdf.output("topics.pdf")