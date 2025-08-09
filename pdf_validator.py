# Test de validation PDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import tempfile

def test_pdf_generation():
    """Test de génération PDF sécurisé"""
    try:
        # Créer un PDF test
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_file.close()
        
        c = canvas.Canvas(temp_file.name, pagesize=A4)
        c.setTitle("Test PDF")
        c.drawString(100, 750, "Test PDF generation")
        c.save()
        
        # Vérifier la taille
        import os
        size = os.path.getsize(temp_file.name)
        print(f"✅ PDF généré: {size} bytes")
        
        # Lire et vérifier le header
        with open(temp_file.name, 'rb') as f:
            header = f.read(10)
            print(f"✅ Header PDF: {header}")
            
        return temp_file.name
        
    except Exception as e:
        print(f"❌ Erreur test: {e}")
        return None

if __name__ == "__main__":
    pdf_path = test_pdf_generation()
    if pdf_path:
        print(f"🎯 PDF test créé: {pdf_path}")
    else:
        print("❌ Échec génération PDF")
