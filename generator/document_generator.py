from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont
import random

CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "\u20ac",
    "GBP": "\u00a3",
    "PKR": "Rs.",
    "AED": "AED",
}


def format_date(date_string, style=1):
    """
    Convert ISO dates into different display formats.
    """

    from datetime import date

    parsed_date = date.fromisoformat(date_string)

    formats = [
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%b %d, %Y",
        "%Y/%m/%d",
    ]

    return parsed_date.strftime(formats[style % len(formats)])


def create_travel_pdf(record, output_path, layout=1):
    """
    Generate a synthetic invoice or booking form PDF.
    """

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    pdf = canvas.Canvas(str(output_path), pagesize=A4)

    width, height = A4

    # Select a different layout.
    if layout % 2 == 0:
        left_margin = 65
        top_position = height - 100
    else:
        left_margin = 45
        top_position = height - 80

    # Document heading.
    if record["document_type"] == "invoice":
        heading = "SUPPLIER INVOICE"
    else:
        heading = "TRAVEL BOOKING FORM"

    pdf.setFont("Helvetica-Bold", 19)
    pdf.setFillColor(colors.HexColor("#17365D"))
    pdf.drawString(left_margin, top_position, "WANDERWAYS TRAVEL")

    pdf.setFont("Helvetica-Bold", 14)
    pdf.setFillColor(colors.black)
    pdf.drawString(left_margin, top_position - 35, heading)

    # Document identification.
    pdf.setFont("Helvetica", 9)
    pdf.drawRightString(
        width - 45,
        top_position,
        f"Document ID: {record['document_id']}"
    )

    # Draw a separator.
    pdf.setStrokeColor(colors.HexColor("#777777"))
    pdf.line(
        left_margin,
        top_position - 48,
        width - 45,
        top_position - 48
    )

    # Prepare document fields.
    symbol = CURRENCY_SYMBOLS.get(
        record["currency"],
        record["currency"]
    )

    fields = [
        ("Supplier Name", record["supplier_name"]),
        ("Booking Reference", record["booking_reference"]),
        ("Issue Date", format_date(record["issue_date"], layout)),
        (
            "Travel Start Date",
            format_date(record["travel_start_date"], layout + 1)
        ),
        (
            "Travel End Date",
            format_date(record["travel_end_date"], layout + 2)
        ),
        ("Passenger Count", str(record["passenger_count"])),
        (
            "Total Amount",
            f"{symbol} {record['total_amount']:,.2f}"
        ),
        ("Currency", record["currency"]),
    ]

    if record["document_type"] == "invoice":
        fields.insert(
            0,
            ("Invoice Number", record["invoice_number"])
        )

    # Draw the field table.
    y_position = top_position - 95

    for index, (label, value) in enumerate(fields):

        if layout % 2 == 0:
            if index % 2 == 0:
                pdf.setFillColor(colors.HexColor("#EAF0F6"))
            else:
                pdf.setFillColor(colors.white)

            pdf.rect(
                left_margin - 8,
                y_position - 8,
                width - left_margin - 37,
                27,
                fill=1,
                stroke=0
            )

        pdf.setFillColor(colors.black)

        pdf.setFont("Helvetica-Bold", 10)
        pdf.drawString(left_margin, y_position, label)

        pdf.setFont("Helvetica", 10)
        pdf.drawString(left_margin + 160, y_position, str(value))

        y_position -= 32

    # Footer.
    pdf.setFont("Helvetica-Oblique", 8)
    pdf.drawString(
        left_margin,
        45,
        "Synthetic sample document - Not a real financial record."
    )

    pdf.save()

    return output_path

def generate_pdf_dataset(records):
    """
    Generate 14 invoice PDFs and 14 booking form PDFs.
    """

    invoice_records = [
        record for record in records
        if record["document_type"] == "invoice"
    ]

    booking_records = [
        record for record in records
        if record["document_type"] == "booking_form"
    ]

    invoice_dir = Path("dataset/pdf/invoices")
    booking_dir = Path("dataset/pdf/booking_forms")

    invoice_dir.mkdir(parents=True, exist_ok=True)
    booking_dir.mkdir(parents=True, exist_ok=True)

    # Generate 14 invoice PDFs.
    for index, record in enumerate(invoice_records[:14], start=1):

        output_path = invoice_dir / f"invoice_{index:02d}.pdf"

        create_travel_pdf(
            record,
            output_path,
            layout=index
        )

    # Generate 14 booking form PDFs.
    for index, record in enumerate(booking_records[:14], start=1):

        output_path = booking_dir / f"booking_{index:02d}.pdf"

        create_travel_pdf(
            record,
            output_path,
            layout=index
        )

    print("PDF generation completed!")
    print(f"Invoice PDFs: {min(len(invoice_records), 14)}")
    print(f"Booking PDFs: {min(len(booking_records), 14)}")


def create_travel_image(record, output_path, layout=1):
    """
    Generate a phone-style image of a synthetic travel document.
    """

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    width, height = 1000, 1300

    # Create a paper document.
    paper = Image.new("RGB", (width, height), "#FDFCF7")
    draw = ImageDraw.Draw(paper)

    try:
        title_font = ImageFont.truetype("arial.ttf", 38)
        heading_font = ImageFont.truetype("arial.ttf", 30)
        body_font = ImageFont.truetype("arial.ttf", 24)
    except OSError:
        title_font = ImageFont.load_default()
        heading_font = ImageFont.load_default()
        body_font = ImageFont.load_default()

    # Document heading.
    draw.text(
        (60, 60),
        "WANDERWAYS TRAVEL",
        fill="#17365D",
        font=title_font
    )

    heading = (
        "SUPPLIER INVOICE"
        if record["document_type"] == "invoice"
        else "TRAVEL BOOKING FORM"
    )

    draw.text(
        (60, 130),
        heading,
        fill="black",
        font=heading_font
    )

    draw.line((60, 195, 940, 195), fill="#777777", width=3)

    symbol = CURRENCY_SYMBOLS.get(
        record["currency"],
        record["currency"]
    )

    fields = [
        ("Supplier Name", record["supplier_name"]),
        ("Booking Reference", record["booking_reference"]),
        ("Issue Date", format_date(record["issue_date"], layout)),
        (
            "Travel Start Date",
            format_date(record["travel_start_date"], layout + 1)
        ),
        (
            "Travel End Date",
            format_date(record["travel_end_date"], layout + 2)
        ),
        ("Passenger Count", str(record["passenger_count"])),
        (
            "Total Amount",
            f"{symbol} {record['total_amount']:,.2f}"
        ),
        ("Currency", record["currency"]),
    ]

    if record["document_type"] == "invoice":
        fields.insert(
            0,
            ("Invoice Number", record["invoice_number"])
        )

    y_position = 250

    for index, (label, value) in enumerate(fields):

        if layout % 2 == 0 and index % 2 == 0:
            draw.rectangle(
                (50, y_position - 8, 950, y_position + 65),
                fill="#EAF0F6"
            )

        draw.text(
            (70, y_position),
            f"{label}:",
            fill="#222222",
            font=body_font
        )

        draw.text(
            (390, y_position),
            str(value),
            fill="#222222",
            font=body_font
        )

        y_position += 100

    draw.line((60, 1150, 940, 1150), fill="#777777", width=2)

    draw.text(
        (60, 1170),
        "Synthetic sample document - Not a real financial record.",
        fill="#555555",
        font=body_font
    )

    # Rotate the document slightly to simulate a phone photograph.
    paper = paper.rotate(
        random.choice([-2, -1, 1, 2]),
        expand=True,
        fillcolor="#D5D5D5"
    )

    # Create a phone-camera-style background.
    background = Image.new("RGB", (1200, 1500), "#B8B8B8")

    x = (1200 - paper.width) // 2
    y = (1500 - paper.height) // 2

    background.paste(paper, (x, y))

    background.save(output_path, format="PNG")

    return output_path


def generate_png_dataset(records):
    """
    Generate 3 invoice PNGs and 4 booking form PNGs.
    """

    invoice_records = [
        record for record in records
        if record["document_type"] == "invoice"
    ]

    booking_records = [
        record for record in records
        if record["document_type"] == "booking_form"
    ]

    invoice_dir = Path("dataset/png/invoices")
    booking_dir = Path("dataset/png/booking_forms")

    invoice_dir.mkdir(parents=True, exist_ok=True)
    booking_dir.mkdir(parents=True, exist_ok=True)

    for index, record in enumerate(invoice_records[14:17], start=1):

        create_travel_image(
            record,
            invoice_dir / f"invoice_{index:02d}.png",
            layout=index
        )

    for index, record in enumerate(booking_records[14:18], start=1):

        create_travel_image(
            record,
            booking_dir / f"booking_{index:02d}.png",
            layout=index
        )

    print("PNG generation completed!")
    print("Invoice PNGs: 3")
    print("Booking PNGs: 4")


def generate_malformed_documents():
    """
    Generate five deliberately malformed sample documents.
    """

    output_dir = Path("dataset/malformed")
    output_dir.mkdir(parents=True, exist_ok=True)

    malformed_files = {
        "broken_01.pdf": b"",
        
        "broken_02.pdf": b"This is not a valid PDF document.",

        "broken_03.pdf": (
            b"%PDF-1.4\n"
            b"1 0 obj\n"
            b"<< /Type /Catalog"
        ),

        "broken_04.png": b"",

        "broken_05.png": (
            b"\x89PNG\r\n\x1a\n"
            b"\x00\x00\x00\x0dIHDR"
        ),
    }

    for filename, content in malformed_files.items():

        output_path = output_dir / filename

        with output_path.open("wb") as file:
            file.write(content)

        print(f"Created malformed document: {filename}")

    print("\nTotal malformed documents: 5")