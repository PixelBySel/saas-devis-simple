# Remplacez votre fonction export_pdf dans app.py par celle-ci :

@app.route('/pdf/<int:devis_id>')
def export_pdf(devis_id):
    """Export PDF sécurisé et compatible"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        from flask import make_response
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
        
        # Créer un PDF dans un buffer temporaire sécurisé
        import io
        buffer = io.BytesIO()
        
        # Générer le PDF directement dans le buffer
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4
        
        # Métadonnées PDF sécurisées
        c.setTitle(f"Devis #{devis_id}")
        c.setAuthor("SaaS Devis IA")
        c.setSubject("Devis automatique")
        c.setCreator("SaaS Devis IA Pro")
        
        # En-tête sécurisé
        c.setFillColor(colors.HexColor('#dc2626'))
        c.rect(0, height-80, width, 80, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(50, height-50, "DEVIS AUTOMATIQUE IA")
        
        # Informations sécurisées (échappement des caractères)
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(50, height-120, f"Devis #{devis_id:04d}")
        
        # Date sécurisée
        c.setFont("Helvetica", 10)
        c.drawString(400, height-120, f"Date: {datetime.now().strftime('%d/%m/%Y')}")
        
        # Contenu sécurisé avec gestion des caractères spéciaux
        c.setFont("Helvetica", 11)
        y = height - 170
        
        # Description sécurisée (limitation et échappement)
        desc_secure = str(devis[1])[:80].encode('utf-8', 'ignore').decode('utf-8')
        c.drawString(50, y, f"Description: {desc_secure}")
        y -= 25
        
        # Secteur sécurisé
        secteur_secure = str(devis[2] or 'Non spécifié')[:30]
        c.drawString(50, y, f"Secteur: {secteur_secure}")
        y -= 25
        
        # Montants sécurisés
        total_ht = float(devis[3] or 0)
        total_ttc = float(devis[4] or 0)
        
        c.drawString(50, y, f"Total HT: {total_ht:,.2f} EUR")
        y -= 25
        c.drawString(50, y, f"Total TTC: {total_ttc:,.2f} EUR")
        y -= 40
        
        # Mentions légales sécurisées
        c.setFont("Helvetica", 8)
        c.drawString(50, 80, "Document genere automatiquement par SaaS Devis IA Pro")
        c.drawString(50, 70, f"Generation: {datetime.now().strftime('%d/%m/%Y a %H:%M')}")
        c.drawString(50, 60, "Devis valable 30 jours - TVA 20%")
        
        # Finaliser le PDF
        c.save()
        
        # Récupérer les données du buffer
        pdf_data = buffer.getvalue()
        buffer.close()
        
        # Créer une réponse sécurisée
        response = make_response(pdf_data)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = f'attachment; filename="devis_{devis_id:04d}.pdf"'
        response.headers['Content-Length'] = len(pdf_data)
        response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'
        
        return response
        
    except Exception as e:
        print(f"❌ Erreur PDF: {str(e)}")
        return f"Erreur génération PDF: {str(e)}", 500

# Instructions:
# 1. Remplacez la fonction export_pdf dans app.py
# 2. Redémarrez python app.py
# 3. Testez le téléchargement PDF
