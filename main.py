from fpdf import FPDF
import pandas as pd


pdf = FPDF(orientation='P', unit='mm', format='A4')
pdf.set_auto_page_break(auto=False, margin=0)
df = pd.read_csv('topics.csv')

for index, row in df.iterrows():

    #Set the main page for the topic
    pdf.set_font("Arial", style="B", size=24)
    pdf.add_page()
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 12, txt=row['Topic'], ln=1, align='L')
    pdf.line(10, 22, 200, 22)

    #Set the footer for main page
    pdf.set_y(-15)
    pdf.set_font('Arial', 'I', 8)
    pdf.cell(0, 10, row['Topic'], 0, 0, 'R')

    #Set the remaining pages for the topic
    for i in range(row["Pages"] -1):
        pdf.add_page()
        #Set the footer for remaining pages
        pdf.set_y(-15)
        pdf.set_font('Arial', 'I', 8)
        pdf.cell(0, 10, row['Topic'], 0, 0, 'R')

pdf.output("topics.pdf")