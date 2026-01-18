import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# -----------------------------
# READ DATA
# -----------------------------
data = pd.read_csv("data.csv")

# -----------------------------
# DATA ANALYSIS
# -----------------------------
average_marks = data["Marks"].mean()
highest_marks = data["Marks"].max()
lowest_marks = data["Marks"].min()

# -----------------------------
# PDF REPORT GENERATION
# -----------------------------
file_name = "Student_Report.pdf"
pdf = canvas.Canvas(file_name, pagesize=A4)
width, height = A4

# Title
pdf.setFont("Helvetica-Bold", 18)
pdf.drawCentredString(width / 2, height - 50, "Student Performance Report")

# Content
pdf.setFont("Helvetica", 12)
y_position = height - 100

pdf.drawString(50, y_position, f"Total Students: {len(data)}")
y_position -= 25

pdf.drawString(50, y_position, f"Average Marks: {average_marks:.2f}")
y_position -= 25

pdf.drawString(50, y_position, f"Highest Marks: {highest_marks}")
y_position -= 25

pdf.drawString(50, y_position, f"Lowest Marks: {lowest_marks}")
y_position -= 40

# Student Table
pdf.setFont("Helvetica-Bold", 12)
pdf.drawString(50, y_position, "Student Details:")
y_position -= 25

pdf.setFont("Helvetica", 12)
for index, row in data.iterrows():
    pdf.drawString(60, y_position, f"{row['Name']} - {row['Marks']} marks")
    y_position -= 20

# Footer
pdf.setFont("Helvetica-Oblique", 10)
pdf.drawString(50, 50, "Report generated automatically using Python & ReportLab")

pdf.save()

print("PDF report generated successfully!")
