from flask import Blueprint, request, jsonify
import json

ai_lab_bp = Blueprint('ai_lab', __name__)

@ai_lab_bp.route('/sentiment-analysis', methods=['POST'])
def analyze_sentiment():
    """Analyser le sentiment d'un texte"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()

        if not text:
            return jsonify({'error': 'Texte manquant'}), 400

        sentiment = "positif"
        confidence = 0.95
        explanation = "Ceci est une analyse de sentiment simulée."

        if "triste" in text.lower() or "mauvais" in text.lower():
            sentiment = "négatif"
            confidence = 0.80
            explanation = "Le texte semble contenir des mots négatifs."
        elif "heureux" in text.lower() or "bon" in text.lower():
            sentiment = "positif"
            confidence = 0.90
            explanation = "Le texte semble contenir des mots positifs."
        else:
            sentiment = "neutre"
            confidence = 0.60
            explanation = "Le sentiment du texte semble neutre."


        result = {
            "sentiment": sentiment,
            "confidence": confidence,
            "explanation": explanation
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': f'Erreur d\'analyse: {str(e)}'}), 500

@ai_lab_bp.route('/text-generation', methods=['POST'])
def generate_text():
    """Générer du texte créatif"""
    try:
        data = request.get_json()
        prompt = data.get('prompt', '').strip()
        max_words = data.get('max_words', 100)

        if not prompt:
            return jsonify({'error': 'Prompt manquant'}), 400

        generated_text = f"Texte généré pour le prompt : '{prompt}'. Ceci est une simulation. Le texte devrait faire environ {max_words} mots."
        word_count = len(generated_text.split())

        return jsonify({
            'generated_text': generated_text,
            'word_count': word_count,
            'prompt': prompt
        })

    except Exception as e:
        return jsonify({'error': f'Erreur de génération: {str(e)}'}), 500

@ai_lab_bp.route('/code-analysis', methods=['POST'])
def analyze_code():
    """Analyser et améliorer du code"""
    try:
        data = request.get_json()
        code = data.get('code', '').strip()
        language = data.get('language', 'python')

        if not code:
            return jsonify({'error': 'Code manquant'}), 400

        result = {
            "quality_score": 8,
            "issues": ["Ceci est une analyse de code simulée."],
            "suggestions": ["Pensez à ajouter plus de commentaires.", "Utilisez des noms de variables plus descriptifs."],
            "improved_code": f"# Code amélioré (simulation) pour {language}\n{code}\n# Ajout de commentaires et de meilleures variables."
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({'error': f'Erreur d\'analyse: {str(e)}'}), 500

@ai_lab_bp.route('/smart-translation', methods=['POST'])
def smart_translate():
    """Traduction intelligente avec contexte"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        target_language = data.get('target_language', 'en')
        context = data.get('context', '')

        if not text:
            return jsonify({'error': 'Texte manquant'}), 400

        translated_text = f"'{text}' traduit en '{target_language}' (simulation). Contexte utilisé: {bool(context)}"

        return jsonify({
            'translated_text': translated_text,
            'source_text': text,
            'target_language': target_language,
            'context_used': bool(context)
        })

    except Exception as e:
        return jsonify({'error': f'Erreur de traduction: {str(e)}'}), 500

@ai_lab_bp.route('/creative-writing', methods=['POST'])
def creative_writing():
    """Assistance à l'écriture créative"""
    try:
        data = request.get_json()
        genre = data.get('genre', 'général')
        theme = data.get('theme', '')
        style = data.get('style', 'narratif')
        length = data.get('length', 'court')

        if not theme:
            return jsonify({'error': 'Thème manquant'}), 400

        creative_text = f"Texte créatif simulé pour le genre '{genre}', sur le thème '{theme}', avec un style '{style}' et une longueur '{length}'."
        actual_word_count = len(creative_text.split())

        return jsonify({
            'creative_text': creative_text,
            'word_count': actual_word_count,
            'genre': genre,
            'theme': theme,
            'style': style
        })

    except Exception as e:
        return jsonify({'error': f'Erreur de création: {str(e)}'}), 500

@ai_lab_bp.route('/data-insights', methods=['POST'])
def analyze_data():
    """Analyser des données et fournir des insights"""
    try:
        data = request.get_json()
        dataset_description = data.get('dataset_description', '')
        data_sample = data.get('data_sample', '')
        analysis_type = data.get('analysis_type', 'général')

        if not dataset_description and not data_sample:
            return jsonify({'error': 'Description ou échantillon de données manquant'}), 400

        insights = f"Insights simulés pour l'analyse de type '{analysis_type}'. Description fournie: {bool(dataset_description)}, Échantillon fourni: {bool(data_sample)}."

        return jsonify({
            'insights': insights,
            'analysis_type': analysis_type,
            'has_sample': bool(data_sample),
            'has_description': bool(dataset_description)
        })

    except Exception as e:
        return jsonify({'error': f'Erreur d\'analyse: {str(e)}'}), 500

@ai_lab_bp.route('/capabilities', methods=['GET'])
def get_capabilities():
    """Obtenir la liste des capacités du laboratoire IA"""
    capabilities = {
        'sentiment_analysis': {
            'name': 'Analyse de Sentiment',
            'description': 'Analyse le sentiment d\'un texte (positif, négatif, neutre)',
            'endpoint': '/sentiment-analysis',
            'parameters': ['text']
        },
        'text_generation': {
            'name': 'Génération de Texte',
            'description': 'Génère du contenu créatif à partir d\'un prompt',
            'endpoint': '/text-generation',
            'parameters': ['prompt', 'max_words']
        },
        'code_analysis': {
            'name': 'Analyse de Code',
            'description': 'Analyse du code et suggestions d\'amélioration',
            'endpoint': '/code-analysis',
            'parameters': ['code', 'language']
        },
        'smart_translation': {
            'name': 'Traduction Intelligente',
            'description': 'Traduction avec prise en compte du contexte',
            'endpoint': '/smart-translation',
            'parameters': ['text', 'target_language', 'context']
        },
        'creative_writing': {
            'name': 'Écriture Créative',
            'description': 'Assistance à l\'écriture créative par genre et style',
            'endpoint': '/creative-writing',
            'parameters': ['genre', 'theme', 'style', 'length']
        },
        'data_insights': {
            'name': 'Analyse de Données',
            'description': 'Insights et recommandations sur des datasets',
            'endpoint': '/data-insights',
            'parameters': ['dataset_description', 'data_sample', 'analysis_type']
        }
    }
    
    return jsonify(capabilities)