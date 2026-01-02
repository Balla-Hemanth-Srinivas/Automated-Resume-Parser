import re
import spacy
from typing import Dict, List

class ResumeParser:
    """Resume parser using spaCy NLP"""
    
    def __init__(self):
        """Initialize parser with spaCy model"""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            print("Downloading spaCy model 'en_core_web_sm'...")
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
            self.nlp = spacy.load("en_core_web_sm")
        
        # Predefined skill keywords (expandable)
        self.skills_keywords = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 
                          'kotlin', 'go', 'rust', 'typescript', 'scala', 'r', 'matlab'],
            'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django', 
                   'flask', 'fastapi', 'spring', 'asp.net', 'jquery', 'bootstrap', 'tailwind'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis', 'cassandra', 
                        'dynamodb', 'sqlite', 'mariadb', 'elasticsearch'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes', 'terraform', 'jenkins', 
                     'ci/cd', 'devops', 'ansible', 'chef', 'puppet'],
            'data': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'scikit-learn', 
                    'pandas', 'numpy', 'data analysis', 'statistics', 'nlp', 'computer vision'],
            'tools': ['git', 'github', 'gitlab', 'jira', 'confluence', 'slack', 'trello', 
                     'visual studio', 'intellij', 'eclipse', 'postman'],
            'other': ['agile', 'scrum', 'rest api', 'graphql', 'microservices', 'testing', 
                     'debugging', 'linux', 'windows', 'macos']
        }
        
        # Degree keywords
        self.degree_keywords = [
            'bachelor', 'master', 'phd', 'doctorate', 'mba', 'b.tech', 'm.tech', 'b.e', 'm.e',
            'b.sc', 'm.sc', 'bca', 'mca', 'diploma', 'associate', 'undergraduate', 'graduate'
        ]
    
    def extract_name(self, text: str) -> str:
        """
        Extract candidate name from resume text
        Uses first PERSON entity found or first line
        """
        doc = self.nlp(text[:500])  # Check first 500 chars
        
        # Try to find PERSON entity
        for ent in doc.ents:
            if ent.label_ == 'PERSON':
                return ent.text.strip()
        
        # Fallback: use first non-empty line
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line and len(line) < 100:  # Name shouldn't be too long
                return line
        
        return "Unknown"
    
    def extract_email(self, text: str) -> str:
        """Extract email address using regex"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        matches = re.findall(email_pattern, text)
        return matches[0] if matches else None
    
    def extract_phone(self, text: str) -> str:
        """Extract phone number using regex"""
        # Pattern for various phone formats
        phone_patterns = [
            r'\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # +1-234-567-8900
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # (234) 567-8900
            r'\d{10}',  # 2345678900
        ]
        
        for pattern in phone_patterns:
            matches = re.findall(pattern, text)
            if matches:
                return matches[0]
        
        return None
    
    def extract_skills(self, text: str) -> List[Dict[str, str]]:
        """
        Extract skills from resume text
        Returns list of dicts with skill_name and category
        """
        text_lower = text.lower()
        found_skills = []
        
        for category, skills in self.skills_keywords.items():
            for skill in skills:
                # Use word boundaries to avoid partial matches
                pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                if re.search(pattern, text_lower):
                    found_skills.append({
                        'skill_name': skill.title(),
                        'category': category
                    })
        
        return found_skills
    
    def extract_education(self, text: str) -> List[Dict[str, str]]:
        """
        Extract education information
        Returns list of dicts with degree, institution, year, field_of_study
        """
        education_list = []
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            # Check if line contains degree keyword
            for degree_keyword in self.degree_keywords:
                if degree_keyword in line_lower:
                    # Extract year (4 digits)
                    year_match = re.search(r'\b(19|20)\d{2}\b', line)
                    year = year_match.group(0) if year_match else None
                    
                    # Try to find institution in nearby lines
                    institution = None
                    for j in range(max(0, i-2), min(len(lines), i+3)):
                        if j != i and lines[j].strip():
                            # Look for university/college/institute keywords
                            if any(word in lines[j].lower() for word in ['university', 'college', 'institute', 'school']):
                                institution = lines[j].strip()
                                break
                    
                    education_list.append({
                        'degree': line.strip(),
                        'institution': institution,
                        'year': year,
                        'field_of_study': None  # Can be enhanced with more parsing
                    })
                    break
        
        return education_list
    
    def extract_experience(self, text: str) -> List[Dict[str, str]]:
        """
        Extract work experience
        Returns list of dicts with company, position, duration, description
        """
        experience_list = []
        
        # Look for common experience section headers
        experience_section = None
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            if any(header in line_lower for header in ['experience', 'employment', 'work history']):
                # Extract next 20 lines as experience section
                experience_section = '\n'.join(lines[i:i+20])
                break
        
        if experience_section:
            # Look for date ranges (e.g., "2020-2023", "Jan 2020 - Dec 2023")
            date_pattern = r'(\d{4}|\w{3}\s+\d{4})\s*[-–]\s*(\d{4}|\w{3}\s+\d{4}|present|current)'
            matches = re.finditer(date_pattern, experience_section, re.IGNORECASE)
            
            for match in matches:
                duration = match.group(0)
                # Get surrounding context for company/position
                start_pos = max(0, match.start() - 100)
                end_pos = min(len(experience_section), match.end() + 200)
                context = experience_section[start_pos:end_pos]
                
                experience_list.append({
                    'company': None,  # Can be enhanced with more parsing
                    'position': None,  # Can be enhanced with more parsing
                    'duration': duration,
                    'description': context.strip()
                })
        
        return experience_list
    
    def parse_resume(self, text: str) -> Dict:
        """
        Main parsing function that extracts all information
        
        Args:
            text (str): Resume text content
            
        Returns:
            dict: Parsed resume data
        """
        return {
            'name': self.extract_name(text),
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'skills': self.extract_skills(text),
            'education': self.extract_education(text),
            'experience': self.extract_experience(text),
            'resume_text': text
        }
