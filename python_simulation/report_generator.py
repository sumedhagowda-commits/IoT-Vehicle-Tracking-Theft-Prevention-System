import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle
)

from reportlab.lib import colors


def generate_pdf():

    df = pd.read_csv(
        "data/vehicle_history.csv"
    )

    pdf = SimpleDocTemplate(
        "outputs/location_report.pdf"
    )

    data = [df.columns.tolist()] + df.values.tolist()

    table = Table(data)

    table.setStyle(
        TableStyle([
            ('GRID', (0,0), (-1,-1), 1, colors.black)
        ])
    )

    pdf.build([table])

    print(
        "PDF Report Generated"
    )