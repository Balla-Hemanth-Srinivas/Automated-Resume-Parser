from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
import os

from config import Config
from database import init_db, SessionLocal
from utils.text_extractor import extract_text
from utils.resume_parser import ResumeParser
from services.candidate_service import CandidateService

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
Config.init_app(app)
CORS(app)

# Initialize resume parser
parser = ResumeParser()

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """API root endpoint"""
    return jsonify({
        'message': 'Resume Parser API',
        'version': '1.0',
        'endpoints': {
            'upload': '/api/upload',
            'candidates': '/api/candidates',
            'candidate_detail': '/api/candidates/<id>',
            'search': '/api/search'
        }
    })

@app.route('/api/upload', methods=['POST'])
def upload_resume():
    """
    Upload and parse resume file
    
    Expected: multipart/form-data with 'file' field
    Returns: Parsed candidate data with database ID
    """
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        # Check if file is selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check if file type is allowed
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only PDF and DOCX allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        try:
            # Extract text
            text = extract_text(file_path)
            
            # Parse resume
            parsed_data = parser.parse_resume(text)
            
            # Save to database
            candidate = CandidateService.save_candidate(parsed_data, filename)
            
            return jsonify({
                'message': 'Resume parsed successfully',
                'candidate': candidate.to_dict()
            }), 201
            
        except Exception as e:
            # Clean up file if parsing fails
            if os.path.exists(file_path):
                os.remove(file_path)
            raise e
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/candidates', methods=['GET'])
def get_candidates():
    """
    Get all candidates with pagination
    
    Query params:
        - limit: Number of results (default: 50)
        - offset: Offset for pagination (default: 0)
    """
    try:
        limit = request.args.get('limit', 50, type=int)
        offset = request.args.get('offset', 0, type=int)
        
        candidates = CandidateService.get_all_candidates(limit=limit, offset=offset)
        
        return jsonify({
            'count': len(candidates),
            'candidates': [c.to_dict() for c in candidates]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/candidates/<int:candidate_id>', methods=['GET'])
def get_candidate(candidate_id):
    """Get specific candidate by ID"""
    try:
        candidate = CandidateService.get_candidate_by_id(candidate_id)
        
        if not candidate:
            return jsonify({'error': 'Candidate not found'}), 404
        
        return jsonify(candidate.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/candidates/<int:candidate_id>', methods=['DELETE'])
def delete_candidate(candidate_id):
    """Delete candidate by ID"""
    try:
        success = CandidateService.delete_candidate(candidate_id)
        
        if not success:
            return jsonify({'error': 'Candidate not found'}), 404
        
        return jsonify({'message': 'Candidate deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_candidates():
    """
    Search candidates by various criteria
    
    Query params:
        - q: General search query (name, email, resume text)
        - skill: Skill to search for
        - education: Education keyword
    """
    try:
        query = request.args.get('q')
        skill = request.args.get('skill')
        education = request.args.get('education')
        
        candidates = CandidateService.search_candidates(
            query=query,
            skill=skill,
            education=education
        )
        
        return jsonify({
            'count': len(candidates),
            'candidates': [c.to_dict() for c in candidates]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    # Initialize database
    print("Initializing database...")
    init_db()
    
    # Run app
    print("Starting Flask server...")
    print(f"Upload folder: {Config.UPLOAD_FOLDER}")
    print(f"Database: {Config.DATABASE_URL}")
    app.run(debug=Config.DEBUG, host='0.0.0.0', port=5000)
