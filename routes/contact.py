from flask import Blueprint, request, jsonify
from src.models.user import db
from src.models.contact import ContactMessage

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/submit', methods=['POST'])
def submit_contact():
    try:
        data = request.get_json()
        
        name = data.get('name')
        email = data.get('email')
        subject = data.get('subject', 'No Subject')
        message = data.get('message')
        
        if not name or not email or not message:
            return jsonify({'error': 'Veuillez remplir tous les champs obligatoires.'}), 400
            
        new_message = ContactMessage(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        
        db.session.add(new_message)
        db.session.commit()
        
        return jsonify({
            'message': 'Votre message a été envoyé avec succès !',
            'data': new_message.to_dict()
        }), 201
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de l\'envoi du message: {str(e)}'}), 500
