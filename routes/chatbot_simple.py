import os
from flask import Blueprint, request, jsonify
import json
import random

chatbot_bp = Blueprint('chatbot', __name__)

def detect_language(text):
    """Simple language detection based on keywords"""
    arabic_keywords = ['مرحبا', 'السلام', 'كيف', 'ماذا', 'أين', 'متى', 'لماذا', 'من']
    french_keywords = ['bonjour', 'salut', 'comment', 'quoi', 'où', 'quand', 'pourquoi', 'qui']
    english_keywords = ['hello', 'hi', 'how', 'what', 'where', 'when', 'why', 'who']
    
    text_lower = text.lower()
    
    arabic_count = sum(1 for word in arabic_keywords if word in text_lower)
    french_count = sum(1 for word in french_keywords if word in text_lower)
    english_count = sum(1 for word in english_keywords if word in text_lower)
    
    if arabic_count > 0:
        return 'ar'
    elif french_count > english_count:
        return 'fr'
    else:
        return 'en'

def get_chatbot_response(message, language='fr'):
    """Get predefined responses with animation signals based on keywords"""
    
    message_lower = message.lower()
    
    # Expanded responses with animation signals
    responses = {
        'fr': {
            'greeting': {
                'text': "Bonjour ! Je suis l'assistant IA d'Assia Bouamir. Comment puis-je vous aider ?",
                'animation': 'wave'
            },
            'skills': {
                'text': "Assia maîtrise Python, TensorFlow, PyTorch, Scikit-learn, XGBoost, LightGBM, BERT, spaCy, LSTM, CNN pour le Machine Learning. Elle excelle aussi en Data Engineering avec Pandas, NumPy, Apache Spark, PostgreSQL, MongoDB, Docker. Ses compétences incluent également la visualisation avec Power BI, Tableau, Plotly, et Streamlit.",
                'animation': 'skills_showcase'
            },
            'projects': {
                'text': "Ses projets phares : 🤖 Bilingual Resume Screening (F1-score 0.91, 80% réduction temps) avec Python/BERT/NLP. ⚡ Energy Intelligence (85% précision, prédiction 72h) avec LSTM/Prophet. 🏥 Cardio360° (6 chatbots médicaux, 100% automatisé) avec Prolog/Flask.",
                'animation': 'projects_highlight'
            },
            'experience': {
                'text': "Assia a 6 mois d'expérience avec 4 stages : Full Stack Developer (Compagnie Marocaine des Pompes Funèbres, 2024), AI Voice Assistant Developer (Connect Community, 2023, 92% précision), Web Developer (Accès Tours SARL, 2022), Analyst-Developer (Engineering Valley, 2021).",
                'animation': 'timeline_glow'
            },
            'education': {
                'text': "🎓 Master Intelligence Artificielle (Université Cadi Ayyad Marrakech, 2024-en cours). 🎓 Licence Pro SI & Ingénierie Réseaux (EST Safi, 2023-2024, Très Bien). 🎓 DUT Génie Informatique (EST Safi, 2020-2023, Bien).",
                'animation': 'education_pulse'
            },
            'certifications': {
                'text': "🏆 Machine Learning Specialization (Stanford University, 2024). 🌐 CCNA 1 & 2 (Cisco, 2023). Langues : Arabe (natif), Français (B2), Anglais (B1).",
                'animation': 'certificate_shine'
            },
            'contact': {
                'text': "📧 assiabouamirgi1@gmail.com | 📱 +212 665-211492 | 📍 Marrakech, Maroc | 💻 github.com/assiabouamir",
                'animation': 'contact_bounce'
            },
            'technologies': {
                'text': "Technologies maîtrisées : Python, R, SQL, JavaScript, Flask, FastAPI, REST APIs, Prolog, C++, PHP, Cloud Computing, DevOps, Git, Linux, Docker, Kubernetes.",
                'animation': 'tech_matrix'
            },
            'achievements': {
                'text': "Réalisations clés : 8+ projets ML/AI, 92% précision moyenne, F1-score 0.91 sur NLP, 85% précision prédiction énergétique, 6 chatbots médicaux automatisés, 80% réduction temps de traitement.",
                'animation': 'achievement_sparkle'
            },
            'default': {
                'text': "Je peux vous parler de l'expérience d'Assia, ses projets, compétences, formation, certifications ou informations de contact. Que souhaitez-vous savoir ?",
                'animation': 'gentle_pulse'
            }
        },
        'en': {
            'greeting': {
                'text': "Hello! I'm Assia Bouamir's AI assistant. How can I help you?",
                'animation': 'wave'
            },
            'skills': {
                'text': "Assia masters Python, TensorFlow, PyTorch, Scikit-learn, XGBoost, LightGBM, BERT, spaCy, LSTM, CNN for Machine Learning. She excels in Data Engineering with Pandas, NumPy, Apache Spark, PostgreSQL, MongoDB, Docker. Her skills also include visualization with Power BI, Tableau, Plotly, and Streamlit.",
                'animation': 'skills_showcase'
            },
            'projects': {
                'text': "Her flagship projects: 🤖 Bilingual Resume Screening (F1-score 0.91, 80% time reduction) with Python/BERT/NLP. ⚡ Energy Intelligence (85% accuracy, 72h prediction) with LSTM/Prophet. 🏥 Cardio360° (6 medical chatbots, 100% automated) with Prolog/Flask.",
                'animation': 'projects_highlight'
            },
            'experience': {
                'text': "Assia has 6 months of experience with 4 internships: Full Stack Developer (Compagnie Marocaine des Pompes Funèbres, 2024), AI Voice Assistant Developer (Connect Community, 2023, 92% accuracy), Web Developer (Accès Tours SARL, 2022), Analyst-Developer (Engineering Valley, 2021).",
                'animation': 'timeline_glow'
            },
            'education': {
                'text': "🎓 Master's in Artificial Intelligence (Cadi Ayyad University Marrakech, 2024-ongoing). 🎓 Professional License IS & Network Engineering (EST Safi, 2023-2024, Very Good). 🎓 DUT Computer Engineering (EST Safi, 2020-2023, Good).",
                'animation': 'education_pulse'
            },
            'certifications': {
                'text': "🏆 Machine Learning Specialization (Stanford University, 2024). 🌐 CCNA 1 & 2 (Cisco, 2023). Languages: Arabic (native), French (B2), English (B1).",
                'animation': 'certificate_shine'
            },
            'contact': {
                'text': "📧 assiabouamirgi1@gmail.com | 📱 +212 665-211492 | 📍 Marrakech, Morocco | 💻 github.com/assiabouamir",
                'animation': 'contact_bounce'
            },
            'technologies': {
                'text': "Mastered technologies: Python, R, SQL, JavaScript, Flask, FastAPI, REST APIs, Prolog, C++, PHP, Cloud Computing, DevOps, Git, Linux, Docker, Kubernetes.",
                'animation': 'tech_matrix'
            },
            'achievements': {
                'text': "Key achievements: 8+ ML/AI projects, 92% average accuracy, F1-score 0.91 on NLP, 85% energy prediction accuracy, 6 automated medical chatbots, 80% processing time reduction.",
                'animation': 'achievement_sparkle'
            },
            'default': {
                'text': "I can tell you about Assia's experience, projects, skills, education, certifications or contact information. What would you like to know?",
                'animation': 'gentle_pulse'
            }
        },
        'ar': {
            'greeting': {
                'text': "مرحباً! أنا المساعد الذكي لأسيا بوعمير. كيف يمكنني مساعدتك؟",
                'animation': 'wave'
            },
            'skills': {
                'text': "أسيا تتقن Python، TensorFlow، PyTorch، Scikit-learn، XGBoost، LightGBM، BERT، spaCy، LSTM، CNN للتعلم الآلي. تتفوق في هندسة البيانات مع Pandas، NumPy، Apache Spark، PostgreSQL، MongoDB، Docker. مهاراتها تشمل أيضاً التصور مع Power BI، Tableau، Plotly، وStreamlit.",
                'animation': 'skills_showcase'
            },
            'projects': {
                'text': "مشاريعها الرائدة: 🤖 فحص السير الذاتية ثنائي اللغة (F1-score 0.91، تقليل الوقت 80%) مع Python/BERT/NLP. ⚡ ذكاء الطاقة (دقة 85%، توقع 72 ساعة) مع LSTM/Prophet. 🏥 Cardio360° (6 روبوتات محادثة طبية، أتمتة 100%) مع Prolog/Flask.",
                'animation': 'projects_highlight'
            },
            'experience': {
                'text': "أسيا لديها 6 أشهر من الخبرة مع 4 تدريبات: مطورة Full Stack (الشركة المغربية للجنائز، 2024)، مطورة مساعد صوتي ذكي (Connect Community، 2023، دقة 92%)، مطورة ويب (Accès Tours SARL، 2022)، محللة-مطورة (Engineering Valley، 2021).",
                'animation': 'timeline_glow'
            },
            'education': {
                'text': "🎓 ماجستير في الذكاء الاصطناعي (جامعة القاضي عياض مراكش، 2024-مستمر). 🎓 إجازة مهنية نظم المعلومات وهندسة الشبكات (EST صافي، 2023-2024، ممتاز). 🎓 دبلوم جامعي تقني هندسة الحاسوب (EST صافي، 2020-2023، جيد).",
                'animation': 'education_pulse'
            },
            'certifications': {
                'text': "🏆 تخصص التعلم الآلي (جامعة ستانفورد، 2024). 🌐 CCNA 1 & 2 (سيسكو، 2023). اللغات: العربية (أصلية)، الفرنسية (B2)، الإنجليزية (B1).",
                'animation': 'certificate_shine'
            },
            'contact': {
                'text': "📧 assiabouamirgi1@gmail.com | 📱 +212 665-211492 | 📍 مراكش، المغرب | 💻 github.com/assiabouamir",
                'animation': 'contact_bounce'
            },
            'technologies': {
                'text': "التقنيات المتقنة: Python، R، SQL، JavaScript، Flask، FastAPI، REST APIs، Prolog، C++، PHP، الحوسبة السحابية، DevOps، Git، Linux، Docker، Kubernetes.",
                'animation': 'tech_matrix'
            },
            'achievements': {
                'text': "الإنجازات الرئيسية: 8+ مشاريع ML/AI، دقة متوسطة 92%، F1-score 0.91 في NLP، دقة توقع الطاقة 85%، 6 روبوتات محادثة طبية مؤتمتة، تقليل وقت المعالجة 80%.",
                'animation': 'achievement_sparkle'
            },
            'default': {
                'text': "يمكنني إخبارك عن خبرة أسيا، مشاريعها، مهاراتها، تعليمها، شهاداتها أو معلومات الاتصال. ماذا تريد أن تعرف؟",
                'animation': 'gentle_pulse'
            }
        }
    }
    
    lang_responses = responses.get(language, responses['fr'])
    
    # Enhanced keyword matching with more categories
    if any(word in message_lower for word in ['bonjour', 'salut', 'hello', 'hi', 'مرحبا', 'السلام']):
        return lang_responses['greeting']
    elif any(word in message_lower for word in ['compétence', 'skill', 'technologie', 'technology', 'مهارة', 'تقنية', 'machine learning', 'ml', 'ai', 'intelligence']):
        return lang_responses['skills']
    elif any(word in message_lower for word in ['projet', 'project', 'travail', 'work', 'مشروع', 'عمل']):
        return lang_responses['projects']
    elif any(word in message_lower for word in ['expérience', 'experience', 'stage', 'internship', 'خبرة', 'تدريب']):
        return lang_responses['experience']
    elif any(word in message_lower for word in ['formation', 'education', 'étude', 'study', 'تعليم', 'دراسة', 'université', 'university']):
        return lang_responses['education']
    elif any(word in message_lower for word in ['certification', 'diplôme', 'certificate', 'شهادة', 'langue', 'language']):
        return lang_responses['certifications']
    elif any(word in message_lower for word in ['contact', 'email', 'téléphone', 'phone', 'اتصال', 'هاتف', 'بريد']):
        return lang_responses['contact']
    elif any(word in message_lower for word in ['technologie', 'outil', 'tool', 'framework', 'أداة', 'إطار']):
        return lang_responses['technologies']
    elif any(word in message_lower for word in ['réalisation', 'achievement', 'résultat', 'result', 'إنجاز', 'نتيجة']):
        return lang_responses['achievements']
    else:
        return lang_responses['default']

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    """Handle text chat messages with animation signals"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        language = data.get('language', 'auto')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Auto-detect language if not specified
        if language == 'auto':
            language = detect_language(message)
        
        # Get chatbot response with animation signal
        response_data = get_chatbot_response(message, language)
        
        return jsonify({
            'response': response_data['text'],
            'animation': response_data['animation'],
            'detected_language': language,
            'status': 'success'
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'animation': 'error_shake',
            'status': 'error'
        }), 500

