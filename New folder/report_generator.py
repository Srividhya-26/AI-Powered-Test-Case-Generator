import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def generate_csv(data, filename="generated_report.csv"):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"✅ CSV file saved: {filename}")

def generate_pdf(data, filename="generated_report.pdf"):
    c = canvas.Canvas(filename, pagesize=A4)
    width, height = A4
    y = height - 50

    for i, item in enumerate(data, 1):
        c.setFont("Helvetica-Bold", 12)
        c.drawString(40, y, f"Requirement {i}: {item['requirement']}")
        y -= 15

        c.setFont("Helvetica", 10)
        c.drawString(60, y, f"Actor: {item['actor']} | Action: {item['action']}")
        y -= 12

        c.drawString(60, y, f"Condition: {item['condition']}")
        y -= 12

        c.drawString(60, y, f"Expected Outcome: {item['outcome']}")
        y -= 12

        c.drawString(60, y, f"BDD: {item['bdd'][:200]}")
        y -= 25

        if y < 100:
            c.showPage()
            y = height - 50

    c.save()
    print(f"✅ PDF file saved: {filename}")