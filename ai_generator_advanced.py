import re
import json
from datetime import datetime

class AdvancedAIQuoteGenerator:
    """Générateur IA avancé - Version complète basée sur votre ancien système"""
    
    def __init__(self):
        self.price_database = {
            'renovation': {
                'cuisine': {'prix_m2': 400, 'unite': 'm²', 'description': 'Rénovation cuisine complète'},
                'salle_bain': {'prix_m2': 600, 'unite': 'm²', 'description': 'Rénovation salle de bain'},
                'carrelage': {'prix_m2': 45, 'unite': 'm²', 'description': 'Pose carrelage sol/mur'},
                'peinture': {'prix_m2': 25, 'unite': 'm²', 'description': 'Peinture murs et plafonds'},
                'parquet': {'prix_m2': 55, 'unite': 'm²', 'description': 'Pose parquet massif'},
                'electricite': {'prix_point': 80, 'unite': 'point', 'description': 'Installation électrique'},
                'plomberie': {'prix_point': 120, 'unite': 'point', 'description': 'Installation plomberie'}
            },
            'web': {
                'site_vitrine': {'prix_page': 200, 'unite': 'page', 'description': 'Page site vitrine'},
                'ecommerce': {'prix_produit': 15, 'unite': 'produit', 'description': 'Produit e-commerce'},
                'app_web': {'prix_fonctionnalite': 500, 'unite': 'fonctionnalité', 'description': 'Fonctionnalité application'},
                'maintenance': {'prix_mois': 150, 'unite': 'mois', 'description': 'Maintenance mensuelle'},
                'seo': {'prix_mot_cle': 50, 'unite': 'mot-clé', 'description': 'Optimisation SEO'},
                'formation': {'prix_heure': 80, 'unite': 'heure', 'description': 'Formation utilisateur'}
            },
            'marketing': {
                'campagne_ads': {'prix_mois': 800, 'unite': 'mois', 'description': 'Campagne publicitaire'},
                'reseaux_sociaux': {'prix_post': 25, 'unite': 'post', 'description': 'Publication réseaux sociaux'},
                'creation_contenu': {'prix_article': 150, 'unite': 'article', 'description': 'Rédaction article'},
                'design_graphique': {'prix_visuel': 80, 'unite': 'visuel', 'description': 'Création graphique'},
                'email_marketing': {'prix_campagne': 200, 'unite': 'campagne', 'description': 'Campagne email'},
                'audit_marketing': {'prix_audit': 1200, 'unite': 'audit', 'description': 'Audit marketing complet'}
            }
        }
    
    def analyze_project_description(self, description, secteur):
        """Analyse IA avancée - comme votre ancien système"""
        print(f"🤖 IA - Analyse: {description[:50]}...")
        
        analysis = {
            'secteur': secteur,
            'description_originale': description,
            'elements_detectes': [],
            'quantites_extraites': {},
            'complexite': 'moyenne',
            'score_confiance': 0.8
        }
        
        # Extraction intelligente
        desc_lower = description.lower()
        surfaces = re.findall(r'(\d+)\s*m[²2]', desc_lower)
        nombres = re.findall(r'(\d+)', description)
        
        if surfaces:
            analysis['quantites_extraites']['surface'] = int(surfaces[0])
        
        # Analyse par secteur
        if secteur == 'renovation':
            elements = self._analyze_renovation_ai(desc_lower)
            analysis['elements_detectes'] = elements
            analysis['complexite'] = 'complexe' if len(elements) > 3 else 'moyenne'
            
        elif secteur == 'web':
            elements = self._analyze_web_ai(desc_lower)
            analysis['elements_detectes'] = elements
            analysis['nb_items'] = int(nombres[0]) if nombres else 8
            
        elif secteur == 'marketing':
            elements = self._analyze_marketing_ai(desc_lower)
            analysis['elements_detectes'] = elements
            analysis['duree_mois'] = int(nombres[0]) if nombres and 'mois' in desc_lower else 3
        
        print(f"✅ IA détectée: {elements}")
        return analysis
    
    def _analyze_renovation_ai(self, desc_lower):
        """IA spécialisée rénovation"""
        elements = []
        
        renovation_keywords = {
            'cuisine': ['cuisine', 'kitchen', 'meuble cuisine', 'électroménager'],
            'salle_bain': ['salle de bain', 'sdb', 'douche', 'baignoire'],
            'carrelage': ['carrelage', 'carreaux', 'faience', 'sol'],
            'peinture': ['peinture', 'peindre', 'couleur', 'mur'],
            'parquet': ['parquet', 'bois', 'plancher'],
            'electricite': ['électrique', 'prise', 'éclairage', 'tableau'],
            'plomberie': ['plomberie', 'tuyau', 'robinet', 'canalisation']
        }
        
        for element, keywords in renovation_keywords.items():
            if any(keyword in desc_lower for keyword in keywords):
                elements.append(element)
        
        return elements
    
    def _analyze_web_ai(self, desc_lower):
        """IA spécialisée web"""
        elements = []
        
        web_keywords = {
            'site_vitrine': ['site vitrine', 'site web', 'présentation'],
            'ecommerce': ['e-commerce', 'boutique', 'vente', 'produit'],
            'app_web': ['application', 'app', 'plateforme', 'dashboard'],
            'maintenance': ['maintenance', 'mise à jour', 'support'],
            'seo': ['seo', 'référencement', 'google'],
            'formation': ['formation', 'apprentissage', 'tutoriel']
        }
        
        for element, keywords in web_keywords.items():
            if any(keyword in desc_lower for keyword in keywords):
                elements.append(element)
        
        return elements
    
    def _analyze_marketing_ai(self, desc_lower):
        """IA spécialisée marketing"""
        elements = []
        
        marketing_keywords = {
            'campagne_ads': ['publicité', 'ads', 'google ads', 'facebook'],
            'reseaux_sociaux': ['réseaux sociaux', 'instagram', 'linkedin'],
            'creation_contenu': ['contenu', 'article', 'blog', 'rédaction'],
            'design_graphique': ['design', 'graphique', 'logo', 'visuel'],
            'email_marketing': ['email', 'newsletter', 'mailing'],
            'audit_marketing': ['audit', 'analyse', 'stratégie']
        }
        
        for element, keywords in marketing_keywords.items():
            if any(keyword in desc_lower for keyword in keywords):
                elements.append(element)
        
        return elements
    
    def generate_quote(self, analysis):
        """Génération IA du devis"""
        print(f"🚀 IA - Génération devis...")
        
        secteur = analysis['secteur']
        elements = analysis['elements_detectes']
        
        items = []
        total_ht = 0
        
        for element in elements:
            if element in self.price_database[secteur]:
                item_data = self.price_database[secteur][element]
                
                # Calcul intelligent des quantités
                if element in ['cuisine', 'salle_bain', 'carrelage', 'peinture', 'parquet']:
                    quantity = analysis['quantites_extraites'].get('surface', 15)
                elif element in ['site_vitrine', 'ecommerce']:
                    quantity = analysis.get('nb_items', 8)
                elif element in ['campagne_ads', 'reseaux_sociaux']:
                    quantity = analysis.get('duree_mois', 3)
                else:
                    quantity = 1
                
                # Prix intelligent selon complexité
                base_price = list(item_data.values())[0]
                if analysis['complexite'] == 'complexe':
                    unit_price = base_price * 1.15
                else:
                    unit_price = base_price
                
                total_price = quantity * unit_price
                
                items.append({
                    'description': item_data['description'],
                    'quantity': quantity,
                    'unit': item_data['unite'],
                    'unit_price': unit_price,
                    'total': total_price
                })
                
                total_ht += total_price
        
        # Ajustements IA
        if analysis['complexite'] == 'complexe':
            total_ht *= 1.1  # +10% pour complexité
        
        tva = total_ht * 0.20
        total_ttc = total_ht + tva
        
        quote = {
            'numero': f"AI-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            'description': analysis['description_originale'],
            'secteur': secteur,
            'items': items,
            'total_ht': total_ht,
            'total_tva': tva,
            'total_ttc': total_ttc,
            'date': datetime.now().strftime('%d/%m/%Y'),
            'analyse_ia': analysis
        }
        
        print(f"✅ IA - Devis: {total_ttc:.2f}€")
        return quote

# Fonction de compatibilité avec l'ancien système
def QuoteGeneratorV2():
    """Alias pour compatibilité"""
    return AdvancedAIQuoteGenerator()
