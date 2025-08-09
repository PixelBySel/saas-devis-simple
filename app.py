from flask import Flask, render_template, request, jsonify, send_file
import sqlite3
import json
import tempfile
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'dev-key-simple'

def init_db():
    """Initialise la base de données"""
    conn = sqlite3.connect('database/devis.db')
    cursor = conn.cursor()
    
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

# Import de l'IA avancée
from ai_generator_advanced import AdvancedAIQuoteGenerator

@app.route('/')
def index():
    """Page d'accueil - Génération de devis"""
    return render_template('index.html')

@app.route('/api/generate-quote', methods=['POST'])
def api_generate_quote():
    """API de génération de devis IA AVANCÉE"""
    try:
        data = request.get_json()
        description = data.get('description', '')
        secteur = data.get('secteur', 'renovation')
        
        print(f"🤖 API IA appelée - Secteur: {secteur}")
        
        # Génération IA avancée
        generator = AdvancedAIQuoteGenerator()
        analysis = generator.analyze_project_description(description, secteur)
        quote = generator.generate_quote(analysis)
        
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
        print(f"✅ IA - Devis sauvé #{quote_id}")
        
        return jsonify({'success': True, 'quote': quote})
        
    except Exception as e:
        print(f"❌ Erreur IA: {str(e)}")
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

@app.route('/pdf-final/<int:devis_id>')
def pdf_final(devis_id):
    """PDF HTML final qui marche"""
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
<head>
    <title>Devis {devis_id}</title>
    <style>
        body {{ font-family: Arial; padding: 40px; background: white; color: black; max-width: 800px; margin: 0 auto; }}
        h1 {{ color: #dc2626; text-align: center; border-bottom: 2px solid #dc2626; padding-bottom: 20px; }}
        .info {{ margin: 20px 0; }}
        .total {{ background: #f5f5f5; padding: 20px; margin: 20px 0; font-weight: bold; }}
        .buttons {{ text-align: center; margin-top: 30px; }}
        .btn {{ padding: 12px 24px; margin: 0 10px; border: none; border-radius: 6px; cursor: pointer; text-decoration: none; display: inline-block; }}
        .print {{ background: #dc2626; color: white; }}
        .back {{ background: #16a34a; color: white; }}
        @media print {{ .buttons {{ display: none; }} }}
    </style>
</head>
<body>
    <h1>DEVIS #{devis_id}</h1>
    
    <div class="info">
        <p><strong>Description:</strong> {devis[1]}</p>
        <p><strong>Secteur:</strong> {devis[2]}</p>
        <p><strong>Date:</strong> {datetime.now().strftime('%d/%m/%Y')}</p>
    </div>
    
    <div class="total">
        <p>Total HT: {float(devis[3] or 0):,.2f} €</p>
        <p>Total TTC: {float(devis[4] or 0):,.2f} €</p>
    </div>
    
    <div class="buttons">
        <button onclick="window.print()" class="btn print">🖨️ Imprimer / Sauver PDF</button>
        <a href="/" class="btn back">🏠 Accueil</a>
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
