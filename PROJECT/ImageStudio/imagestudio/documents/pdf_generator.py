from reportlab.pdfgen import canvas


def generate_pdf(file_path, width, height, channels, history):

    pdf = canvas.Canvas(file_path)

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, 800, "Digital Document & Image Studio")

    pdf.setFont("Helvetica", 12)

    pdf.drawString(50, 760, f"Dimensions: {width} × {height} px")
    pdf.drawString(50, 740, f"Channels: {channels}")

    pdf.drawString(50, 700, "Processing History:")

    y = 675

    for operation in history:
        pdf.drawString(70, y, f"- {operation[0]}")
        y -= 20

    pdf.save()