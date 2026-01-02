# Automated Resume Parser

An intelligent system to extract and categorize information from resumes (PDF/DOCX) using NLP and store them in a searchable database.

## Features

- 📄 **Multi-format Support**: Extract text from PDF and DOCX files
- 🤖 **NLP-Powered Parsing**: Uses spaCy for intelligent information extraction
- 📊 **Structured Data**: Extracts name, email, phone, skills, education, and experience
- 🔍 **Searchable Database**: SQLite/PostgreSQL database with advanced search capabilities
- 🚀 **REST API**: Flask-based API for easy integration
- 🎯 **Skill Categorization**: Automatically categorizes skills (programming, web, database, cloud, etc.)

## Technologies Used

- **Python 3.8+**
- **Flask** - Web framework
- **spaCy** - NLP and entity recognition
- **PDFPlumber** - PDF text extraction
- **python-docx** - DOCX text extraction
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL/SQLite** - Database

## Installation

### 1. Clone or navigate to the project directory

```bash
cd "Resume Parser"
```

### 2. Create virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Download spaCy model

```bash
python -m spacy download en_core_web_sm
```

### 6. Configure environment (optional)

Copy `.env.example` to `.env` and modify if needed:

```bash
copy .env.example .env
```

By default, the system uses SQLite. To use PostgreSQL, update the `DATABASE_URL` in `.env`.

## Usage

### Start the server

```bash
python app.py
```

The server will start at `http://localhost:5000`

### API Endpoints

#### 1. Upload Resume

```bash
POST /api/upload
Content-Type: multipart/form-data

# Example using curl:
curl -X POST -F "file=@resume.pdf" http://localhost:5000/api/upload
```

**Response:**
```json
{
  "message": "Resume parsed successfully",
  "candidate": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "123-456-7890",
    "skills": [
      {"skill_name": "Python", "category": "programming"},
      {"skill_name": "Flask", "category": "web"}
    ],
    "education": [...],
    "experience": [...]
  }
}
```

#### 2. Get All Candidates

```bash
GET /api/candidates?limit=50&offset=0

# Example:
curl http://localhost:5000/api/candidates
```

#### 3. Get Candidate by ID

```bash
GET /api/candidates/<id>

# Example:
curl http://localhost:5000/api/candidates/1
```

#### 4. Search Candidates

```bash
GET /api/search?q=<query>&skill=<skill>&education=<education>

# Examples:
curl "http://localhost:5000/api/search?skill=python"
curl "http://localhost:5000/api/search?education=bachelor"
curl "http://localhost:5000/api/search?q=john"
```

#### 5. Delete Candidate

```bash
DELETE /api/candidates/<id>

# Example:
curl -X DELETE http://localhost:5000/api/candidates/1
```

## Project Structure

```
Resume Parser/
├── app.py                      # Flask application
├── config.py                   # Configuration
├── database.py                 # Database setup
├── models.py                   # SQLAlchemy models
├── requirements.txt            # Dependencies
├── .env.example               # Environment template
├── utils/
│   ├── text_extractor.py      # PDF/DOCX extraction
│   └── resume_parser.py       # NLP parsing logic
├── services/
│   └── candidate_service.py   # Business logic
└── uploads/                   # Uploaded files
```

## Supported Skills

The parser recognizes skills in the following categories:

- **Programming**: Python, Java, JavaScript, C++, etc.
- **Web**: React, Angular, Vue, Django, Flask, etc.
- **Database**: SQL, MySQL, PostgreSQL, MongoDB, etc.
- **Cloud**: AWS, Azure, GCP, Docker, Kubernetes, etc.
- **Data Science**: Machine Learning, TensorFlow, PyTorch, etc.
- **Tools**: Git, JIRA, Jenkins, etc.

## Database Schema

- **candidates**: Basic candidate information
- **education**: Educational background
- **experience**: Work history
- **skills**: Extracted skills with categories

## Development

### Run in debug mode

The application runs in debug mode by default. To disable:

```python
# In .env
FLASK_DEBUG=False
```

### Using PostgreSQL

1. Install PostgreSQL
2. Create database: `createdb resume_parser`
3. Update `.env`:
```
DATABASE_URL=postgresql://username:password@localhost:5432/resume_parser
```

## Troubleshooting

### spaCy model not found
```bash
python -m spacy download en_core_web_sm
```

### Permission errors on uploads folder
The folder is created automatically, but ensure write permissions.

### Database errors
Delete `resume_parser.db` and restart the application to recreate the database.

## Future Enhancements

- [ ] Support for more file formats (TXT, RTF)
- [ ] Enhanced experience parsing with company/position extraction
- [ ] Resume scoring and ranking
- [ ] Duplicate detection
- [ ] Export to CSV/Excel
- [ ] Web UI for easier interaction
- [ ] Batch upload support

## License

MIT License

## Author

Created as part of CodecTechnologies project
