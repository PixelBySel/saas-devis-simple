# Remplacez votre route /api/generate-quote dans app.py par ceci :

@app.route('/api/generate-quote', methods=['POST'])
def api_generate_quote():
    """API de génération de devis IA AVANCÉE"""
    try:
        data = request.get_json()
        description = data.get('description', '')
        secteur = data.get('secteur', 'renovation')
        
        print(f"🤖 API IA appelée - Secteur: {secteur}")
        
        # Import de la vraie IA
        from ai_generator_advanced import AdvancedAIQuoteGenerator
        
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

# Instructions: 
# 1. Ouvrez app.py
# 2. Trouvez @app.route('/api/generate-quote', methods=['POST'])
# 3. Remplacez toute la fonction par celle ci-dessus
