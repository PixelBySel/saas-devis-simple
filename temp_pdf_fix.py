# Remplacez votre fonction export_pdf par celle-ci dans app.py :

@app.route('/pdf/<int:devis_id>')
def export_pdf(devis_id):
    """Export PDF qui fonctionne dans le navigateur"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from flask import Response
        import tempfile
        import os
        
        # Récupérer le devis
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM devis WHERE id = ?', (devis_id,))
        devis = cursor.fetchone()
        conn.close()
        
        if not devis:
            return "Devis introuvable", 404
        
        # Créer PDF dans un fichier temporaire
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_file.close()
        
        # Générer le PDF
        c = canvas.Canvas(temp_file.name, pagesize=A4)
        width, height = A4
        
        # En-tête
        c.setFillColor(colors.darkred)
        c.rect(0, height-80, width, 80, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(50, height-50, "DEVIS AUTOMATIQUE IA")
        
        # Contenu
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, height-120, f"Devis #{devis[0]:04d}")
        
        c.setFont("Helvetica", 12)
        y = height - 160
        c.drawString(50, y, f"Description: {str(devis[1])}")
        y -= 30
        c.drawString(50, y, f"Secteur: {str(devis[2] or 'General')}")
        y -= 30
        c.drawString(50, y, f"Total HT: {float(devis[3] or 0):,.2f} EUR")
        y -= 30
        c.drawString(50, y, f"Total TTC: {float(devis[4] or 0):,.2f} EUR")
        y -= 50
        c.drawString(50, y, f"Date: {datetime.now().strftime('%d/%m/%Y')}")
        
        c.save()
        
        # Lire le fichier et le retourner
        with open(temp_file.name, 'rb') as pdf_file:
            pdf_data = pdf_file.read()
        
        # Nettoyer le fichier temporaire
        os.unlink(temp_file.name)
        
        # Retourner le PDF avec les bons headers
        response = Response(pdf_data, mimetype='application/pdf')
        response.headers['Content-Disposition'] = f'attachment; filename=devis_{devis_id}.pdf'
        response.headers['Content-Length'] = len(pdf_data)
        
        return response
        
    except Exception as e:
        return f"Erreur PDF: {str(e)}", 500
