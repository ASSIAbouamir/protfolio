import os
import io
import tempfile
from flask import Blueprint, request, jsonify, send_file
from werkzeug.utils import secure_filename
import openai
from gtts import gTTS
from langdetect import detect
import json

chatbot_bp = Blueprint('chatbot', __name__)

# OpenAI client is already configured via environment variables
client = openai.OpenAI()

def detect_language(text):
    """Detect language of input text with improved accuracy"""
    try:
        lang = detect(text)
        
        # Enhanced language mapping with more variations
        language_mapping = {
            'ar': 'ar',
            'arabic': 'ar',
            'fr': 'fr', 
            'french': 'fr',
            'en': 'en',
            'english': 'en',
            'es': 'en',  # Default Spanish to English for now
            'de': 'en',  # Default German to English for now
        }
        
        detected_lang = language_mapping.get(lang, 'en')
        
        # Additional heuristics for better detection
        # Check for Arabic characters
        if any('\u0600' <= char <= '\u06FF' for char in text):
            return 'ar'
        
        # Check for French specific words/patterns
        french_indicators = ['je', 'tu', 'il', 'elle', 'nous', 'vous', 'ils', 'elles', 'le', 'la', 'les', 'un', 'une', 'des', 'du', 'de', 'à', 'avec', 'pour', 'dans', 'sur', 'par', 'sans', 'sous', 'entre', 'chez', 'vers', 'depuis', 'pendant', 'avant', 'après', 'bonjour', 'salut', 'merci', 'au revoir']
        text_lower = text.lower()
        french_count = sum(1 for word in french_indicators if word in text_lower)
        
        # Check for English specific words/patterns  
        english_indicators = ['the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'up', 'about', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'between', 'among', 'hello', 'hi', 'thank', 'thanks', 'goodbye', 'bye']
        english_count = sum(1 for word in english_indicators if word in text_lower)
        
        # Use heuristics if detection is uncertain
        if french_count > english_count and french_count > 0:
            return 'fr'
        elif english_count > french_count and english_count > 0:
            return 'en'
        
        return detected_lang
        
    except Exception as e:
        print(f"Language detection error: {e}")
        return 'en'  # Default to English if detection fails

def get_chatbot_response(message, language='en'):
    """Get response from OpenAI based on message and language"""
    
    # System prompts for different languages
    system_prompts = {
        'ar': """أنت مساعد ذكي لأسيا بوعمير، عالمة البيانات ومهندسة الذكاء الاصطناعي. 
        تجيب على الأسئلة حول خبرتها ومشاريعها ومهاراتها التقنية. 
        كن مفيداً ومهنياً في إجاباتك باللغة العربية.""",
        
        'fr': """Tu es un assistant intelligent pour Assia Bouamir, Data Scientist et AI Engineer. 
        Tu réponds aux questions sur son expérience, ses projets et ses compétences techniques. 
        Sois utile et professionnel dans tes réponses en français.""",
        
        'en': """You are an intelligent assistant for Assia Bouamir, Data Scientist & AI Engineer. 
        You answer questions about her experience, projects, and technical skills. 
        Be helpful and professional in your responses in English."""
    }
    
    # Context about Assia Bouamir
    context = """
    Assia Bouamir Profile:
    - Data Scientist & AI Engineer with 6 months experience
    - Specialized in predictive analytics, NLP, and computer vision
    - Portfolio of 8+ projects with measurable results (F1-score 0.91, 92% accuracy)
    - Currently pursuing Master in Artificial Intelligence at Cadi Ayyad University Marrakech
    - Previous education: Professional License in SI & Network Engineering (Very Good), DUT Computer Engineering (Good)
    
    Key Projects:
    1. Bilingual Resume Screening - AI pipeline with PDF extraction and custom NER (F1-score: 0.91, 80% time reduction)
    2. Energy Intelligence - LSTM/Prophet models for electricity consumption prediction (85% accuracy, 1-72h prediction)
    3. Cardio360° - 6 specialized medical chatbots with Prolog expert system
    
    Technical Skills:
    - ML/AI: Python, TensorFlow, PyTorch, Scikit-learn, XGBoost, BERT, spaCy, LSTM, CNN
    - Data Engineering: Pandas, NumPy, Apache Spark, ETL Pipelines, PostgreSQL, MongoDB
    - Visualization: Power BI, Tableau, Plotly, Streamlit
    - Languages: Arabic (Native), French (B2), English (B1)
    
    Experience:
    - Full Stack Developer Intern at Compagnie Marocaine des Pompes Funèbres (Apr-Jun 2024)
    - AI Voice Assistant Developer Intern at Connect Community (Apr-Jun 2023)
    - Web Developer Intern at Accès Tours SARL (Aug-Sep 2022)
    - Analyst-Developer Intern at Engineering Valley (Jul-Aug 2021)
    
    Certifications:
    - Machine Learning Specialization - Stanford (2024)
    - CCNA 1 & 2 - Cisco (2023)
    
    Contact: assiabouamirgi1@gmail.com, +212 665-211492, Marrakech, Morocco
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompts.get(language, system_prompts['en']) + "\n\n" + context},
                {"role": "user", "content": message}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        error_messages = {
            'ar': 'عذراً، حدث خطأ في معالجة طلبك.',
            'fr': 'Désolé, une erreur s\'est produite lors du traitement de votre demande.',
            'en': 'Sorry, an error occurred while processing your request.'
        }
        return error_messages.get(language, error_messages['en'])

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    """Handle text chat messages"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        language = data.get('language', 'auto')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Auto-detect language if not specified
        if language == 'auto':
            language = detect_language(message)
        
        # Get chatbot response
        response = get_chatbot_response(message, language)
        
        return jsonify({
            'response': response,
            'detected_language': language
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@chatbot_bp.route('/text-to-speech', methods=['POST'])
def text_to_speech():
    """Convert text to speech using gTTS"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        language = data.get('language', 'en')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Map our language codes to gTTS codes
        gtts_lang_mapping = {
            'ar': 'ar',
            'fr': 'fr',
            'en': 'en'
        }
        
        gtts_lang = gtts_lang_mapping.get(language, 'en')
        
        # Generate speech
        tts = gTTS(text=text, lang=gtts_lang, slow=False)
        
        # Save to memory buffer
        audio_buffer = io.BytesIO()
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        
        return send_file(
            audio_buffer,
            mimetype='audio/mpeg',
            as_attachment=True,
            download_name='response.mp3'
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

