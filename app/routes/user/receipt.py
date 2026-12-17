from io import BytesIO

from flask import render_template, send_file, session, redirect, url_for, flash
from fpdf import FPDF

from app import app


def _safe(value):
    # The built-in PDF fonts only support Latin-1 characters
    return str(value).encode('latin-1', 'replace').decode('latin-1')


def build_receipt_pdf(data):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font('Helvetica', 'B', 22)
    pdf.cell(0, 14, 'BankWise', new_x='LMARGIN', new_y='NEXT', align='C')

    pdf.set_font('Helvetica', '', 12)
    pdf.cell(0, 8, 'Your transaction was successful!', new_x='LMARGIN', new_y='NEXT', align='C')
    pdf.ln(8)

    rows = [
        ('Sender', data['sender_name']),
        ('Recipient', data['recipient_name']),
        ('Card number', data['recipient_card_number']),
        ('Amount', '$%.2f' % data['amount']),
    ]
    for label, value in rows:
        pdf.set_font('Helvetica', 'B', 12)
        pdf.cell(45, 10, _safe(label) + ':')
        pdf.set_font('Helvetica', '', 12)
        pdf.cell(0, 10, _safe(value), new_x='LMARGIN', new_y='NEXT')

    pdf.ln(8)
    pdf.set_font('Helvetica', 'I', 11)
    pdf.cell(0, 8, 'Thank you for banking with us.', new_x='LMARGIN', new_y='NEXT', align='C')
    return bytes(pdf.output())


@app.route('/success')
def payment():
    data = session.get('last_receipt')
    if not data:
        flash('No recent transaction found.', 'danger')
        return redirect(url_for('dashboard'))
    return render_template('user/payment.html', amount=data['amount'])


@app.route('/receipt/download')
def download_receipt():
    data = session.get('last_receipt')
    if not data:
        flash('No recent transaction found.', 'danger')
        return redirect(url_for('dashboard'))
    return send_file(
        BytesIO(build_receipt_pdf(data)),
        mimetype='application/pdf',
        as_attachment=True,
        download_name='bankwise_receipt.pdf',
    )