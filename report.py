from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table
from reportlab.lib.units import inch
import pandas as pd

df = pd.read_csv("comments_with_sentiment.csv")
sentiment_counts = df["sentiment"].value_counts()

doc = SimpleDocTemplate("Laporan_Analisis_Sentimen.pdf")
elements = []

styles = getSampleStyleSheet()
elements.append(Paragraph("Laporan Analisis Sentimen YouTube", styles["Title"]))
elements.append(Spacer(1, 0.5 * inch))

data = [["Sentimen", "Jumlah"]]
for sentimen, jumlah in sentiment_counts.items():
    data.append([sentimen, jumlah])

table = Table(data)
elements.append(table)

elements.append(Spacer(1, 0.5 * inch))
elements.append(Image("sentiment_bar_chart.png", width=4*inch, height=3*inch))

doc.build(elements)

print("PDF berhasil dibuat.")