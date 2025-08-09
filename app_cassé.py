from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import json
import tempfile
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'dev-key-simple'

# ================================
# BASE DE DONNÉES SIMPLE
# ================================

def init_db():
    """Initialise la base de données"""
    conn = sqlite3.connect('database/devis.db')
    cursor = conn.cursor()
    
    # Table devis
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS devis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            secteur TEXT,
            total_ht REAL,
            total_ttc REAL,
            items TEXT,
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Table clients
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prenom TEXT,
            email TEXT,
            telephone TEXT,
            entreprise TEXT,
            date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db():
    """Connexion DB simple"""
    return sqlite3.connect('database/devis.db')

# ================================
# IA GÉNÉRATEUR DE DEVIS
# ================================

class AIQuoteGenerator:
    """Générateur IA simplifié"""
    
    def __init__(self):
        self.price_db = {
            'renovation': {
                'cuisine': {'prix_m2': 400, 'unite': 'm²'},
                'salle_bain': {'prix_m2': 600, 'unite': 'm²'},
                'carrelage': {'prix_m2': 45, 'unite': 'm²'},
                'peinture': {'prix_m2': 25, 'unite': 'm²'},
                'electricite': {'prix_point': 80, 'unite': 'point'}
            },
            'web': {
                'site_vitrine': {'prix_page': 200, 'unite': 'page'},
                'ecommerce': {'prix_produit': 15, 'unite': 'produit'},
                'maintenance': {'prix_mois': 150, 'unite': 'mois'}
            },
            'marketing': {
                'campagne_ads': {'prix_mois': 800, 'unite': 'mois'},
                'reseaux_sociaux': {'prix_post': 25, 'unite': 'post'},
                'seo': {'prix_mot_cle': 50, 'unite': 'mot-clé'}
            }
        }
    
    def generate_quote(self, description, secteur):
        """Génère un devis automatiquement"""
        
        # Analyse IA simplifiée
        items = []
        total_ht = 0
        
        if secteur == 'renovation':
            if 'cuisine' in description.lower():
                # Extraire surface (simple)
                surface = 15  # Par défaut
                if 'm²' in description or 'm2' in description:
                    try:
                        import re
                        numbers = re.findall(r'\d+', description)
                        if numbers:
                            surface = int(numbers[0])
                    except:
                        pass
                
                price = surface * self.price_db['renovation']['cuisine']['prix_m2']
                items.append({
                    'description': f'Rénovation cuisine complète {surface}m²',
                    'quantity': surface,
                    'unit': 'm²',
                    'unit_price': self.price_db['renovation']['cuisine']['prix_m2'],
                    'total': price
                })
                total_ht += price
            
            if 'carrelage' in description.lower():
                surface = 25  # Défaut
                price = surface * self.price_db['renovation']['carrelage']['prix_m2']
                items.append({
                    'description': f'Pose carrelage {surface}m²',
                    'quantity': surface,
                    'unit': 'm²', 
                    'unit_price': self.price_db['renovation']['carrelage']['prix_m2'],
                    'total': price
                })
                total_ht += price
        
        elif secteur == 'web':
            if 'ecommerce' in description.lower() or 'e-commerce' in description.lower():
                produits = 50  # Défaut
                price = produits * self.price_db['web']['ecommerce']['prix_produit']
                items.append({
                    'description': f'Site e-commerce {produits} produits',
                    'quantity': produits,
                    'unit': 'produit',
                    'unit_price': self.price_db['web']['ecommerce']['prix_produit'],
                    'total': price
                })
                total_ht += price
            else:
                pages = 8  # Défaut
                price = pages * self.price_db['web']['site_vitrine']['prix_page']
                items.append({
                    'description': f'Site vitrine {pages} pages',
                    'quantity': pages,
                    'unit': 'page',
                    'unit_price': self.price_db['web']['site_vitrine']['prix_page'],
                    'total': price
                })
                total_ht += price
        
        # Calculs finaux
        tva = total_ht * 0.20
        total_ttc = total_ht + tva
        
        return {
            'numero': f"DEV-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            'description': description,
            'secteur': secteur,
            'items': items,
            'total_ht': total_ht,
            'total_tva': tva,
            'total_ttc': total_ttc,
            'date': datetime.now().strftime('%d/%m/%Y')
        }

# ================================
# ROUTES PRINCIPALES
# ================================

@app.route('/')
def index():
    """Page d'accueil - Génération de devis"""
    return render_template('index.html')

@app.route('/api/generate-quote', methods=['POST'])
def api_generate_quote():
    """API de génération de devis IA"""
    try:
        data = request.get_json()
        description = data.get('description', '')
        secteur = data.get('secteur', 'renovation')
        
        # Génération IA
        generator = AIQuoteGenerator()
        quote = generator.generate_quote(description, secteur)
        
        # Sauvegarde en DB
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO devis (description, secteur, total_ht, total_ttc, items)
            VALUES (?, ?, ?, ?, ?)
        ''', (description, secteur, quote['total_ht'], quote['total_ttc'], json.dumps(quote['items'])))
        
        quote_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        quote['id'] = quote_id
        return jsonify({'success': True, 'quote': quote})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/historique')
def historique():
    """Liste des devis générés"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM devis ORDER BY date_creation DESC')
    devis_list = cursor.fetchall()
    conn.close()
    
    return render_template('historique.html', devis_list=devis_list)

@app.route('/clients')
def clients():
    """Gestion des clients"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clients ORDER BY date_creation DESC')
    clients_list = cursor.fetchall()
    conn.close()
    
    return render_template('clients.html', clients=clients_list)

@app.route('/stats')
def stats():
    """Statistiques simples"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Stats de base
    cursor.execute('SELECT COUNT(*), SUM(total_ttc), AVG(total_ttc) FROM devis')
    stats_data = cursor.fetchone()
    
    cursor.execute('SELECT secteur, COUNT(*), SUM(total_ttc) FROM devis GROUP BY secteur')
    sectors_data = cursor.fetchall()
    
    conn.close()
    
    return render_template('stats.html', 
                         total_devis=stats_data[0] or 0,
                         total_ca=stats_data[1] or 0,
                         avg_devis=stats_data[2] or 0,
                         sectors=sectors_data)

@app.route('/pdf/<int:devis_id>')
def export_pdf(devis_id):
    """Export PDF simple qui marche"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import A4
        from reportlab.lib import colors
        
        # Récupérer le devis
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM devis WHERE id = ?', (devis_id,))
        devis = cursor.fetchone()
        conn.close()
        
        if not devis:
            return "Devis introuvable", 404
        
        # Créer PDF
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        temp_file.close()
        
        c = canvas.Canvas(temp_file.name, pagesize=A4)
        width, height = A4
        
        # En-tête
        c.setFillColor(colors.darkred)
        c.rect(0, height-80, width, 80, fill=1)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 24)
        c.drawString(50, height-50, "DEVIS AUTOMATIQUE IA")
        
        # Contenu
        c.setFillColor(colors.black)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height-120, f"Devis #{devis[0]:04d}")
        
        c.setFont("Helvetica", 12)
        c.drawString(50, height-160, f"Description: {devis[1]}")
        c.drawString(50, height-180, f"Secteur: {devis[2]}")
        c.drawString(50, height-220, f"Total HT: {devis[3]:,.2f} €")
        c.drawString(50, height-240, f"Total TTC: {devis[4]:,.2f} €")
        
        c.save()
        
        return send_file(temp_file.name, 
                        as_attachment=True,
                        download_name=f"devis_{devis_id}.pdf")
        
    except Exception as e:
        return f"Erreur PDF: {str(e)}", 500

# ================================
# INITIALISATION
# ================================

if __name__ == '__main__':

@app.route('/pdf-working/<int:devis_id>')
def pdf_working(devis_id):
    """PDF qui marche sans conflit"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM devis WHERE id = ?', (devis_id,))
        devis = cursor.fetchone()
        conn.close()
        
        if not devis:
            return "Devis introuvable", 404
        
        return f"""<!DOCTYPE html>
<html>
<head><title>Devis {devis_id}</title></head>
<body style="font-family: Arial; padding: 40px; background: white; color: black;">
    <h1 style="color: red; text-align: center;">DEVIS #{devis_id}</h1>
    <p><b>Description:</b> {devis[1]}</p>
    <p><b>Secteur:</b> {devis[2]}</p>
    <p><b>Total TTC:</b> {float(devis[4] or 0):.2f} EUR</p>
    <p><b>Date:</b> {datetime.now().strftime('%d/%m/%Y')}</p>
    
    <div style="text-align: center; margin-top: 30px;">
        <button onclick="window.print()" style="background: red; color: white; padding: 12px 24px; border: none; border-radius: 6px;">🖨️ Imprimer PDF</button>
        <a href="/" style="background: green; color: white; padding: 12px 24px; text-decoration: none; border-radius: 6px; margin-left: 10px;">🏠 Accueil</a>
    </div>
</body>
</html>"""
    except Exception as e:
        return f"Erreur: {e}", 500

if __name__ == '__main__':
    print("🚀 SaaS Devis IA - Version Simple")
    print("=" * 40)
    os.makedirs('database', exist_ok=True)
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    init_db()
    print("✅ Base de données initialisée")
    print("🌐 http://localhost:5001")
    print("=" * 40)
    app.run(debug=True, host='0.0.0.0', port=5001)
