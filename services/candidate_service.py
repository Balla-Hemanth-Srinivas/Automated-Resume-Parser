from models import Candidate, Education, Experience, Skill
from database import get_db_session
from sqlalchemy import or_

class CandidateService:
    """Service layer for candidate operations"""
    
    @staticmethod
    def save_candidate(parsed_data, file_name):
        """
        Save parsed resume data to database
        
        Args:
            parsed_data (dict): Parsed resume data from ResumeParser
            file_name (str): Original filename
            
        Returns:
            Candidate: Saved candidate object
        """
        with get_db_session() as session:
            # Create candidate
            candidate = Candidate(
                name=parsed_data.get('name'),
                email=parsed_data.get('email'),
                phone=parsed_data.get('phone'),
                resume_text=parsed_data.get('resume_text'),
                file_name=file_name
            )
            
            session.add(candidate)
            session.flush()  # Get candidate ID
            
            # Add education
            for edu_data in parsed_data.get('education', []):
                education = Education(
                    candidate_id=candidate.id,
                    degree=edu_data.get('degree'),
                    institution=edu_data.get('institution'),
                    year=edu_data.get('year'),
                    field_of_study=edu_data.get('field_of_study')
                )
                session.add(education)
            
            # Add experience
            for exp_data in parsed_data.get('experience', []):
                experience = Experience(
                    candidate_id=candidate.id,
                    company=exp_data.get('company'),
                    position=exp_data.get('position'),
                    duration=exp_data.get('duration'),
                    description=exp_data.get('description')
                )
                session.add(experience)
            
            # Add skills
            for skill_data in parsed_data.get('skills', []):
                skill = Skill(
                    candidate_id=candidate.id,
                    skill_name=skill_data.get('skill_name'),
                    category=skill_data.get('category')
                )
                session.add(skill)
            
            session.commit()
            session.refresh(candidate)
            
            return candidate
    
    @staticmethod
    def get_candidate_by_id(candidate_id):
        """
        Get candidate by ID
        
        Args:
            candidate_id (int): Candidate ID
            
        Returns:
            Candidate: Candidate object or None
        """
        with get_db_session() as session:
            candidate = session.query(Candidate).filter(Candidate.id == candidate_id).first()
            if candidate:
                # Ensure relationships are loaded
                _ = candidate.education
                _ = candidate.experience
                _ = candidate.skills
            return candidate
    
    @staticmethod
    def get_all_candidates(limit=50, offset=0):
        """
        Get all candidates with pagination
        
        Args:
            limit (int): Number of candidates to return
            offset (int): Offset for pagination
            
        Returns:
            list: List of candidate objects
        """
        with get_db_session() as session:
            candidates = session.query(Candidate).limit(limit).offset(offset).all()
            # Load relationships
            for candidate in candidates:
                _ = candidate.education
                _ = candidate.experience
                _ = candidate.skills
            return candidates
    
    @staticmethod
    def search_candidates(query=None, skill=None, education=None):
        """
        Search candidates by various criteria
        
        Args:
            query (str): General search query (searches name, email)
            skill (str): Skill to search for
            education (str): Education keyword to search for
            
        Returns:
            list: List of matching candidates
        """
        with get_db_session() as session:
            q = session.query(Candidate)
            
            # General query search
            if query:
                q = q.filter(
                    or_(
                        Candidate.name.ilike(f'%{query}%'),
                        Candidate.email.ilike(f'%{query}%'),
                        Candidate.resume_text.ilike(f'%{query}%')
                    )
                )
            
            # Skill search
            if skill:
                q = q.join(Candidate.skills).filter(
                    Skill.skill_name.ilike(f'%{skill}%')
                )
            
            # Education search
            if education:
                q = q.join(Candidate.education).filter(
                    or_(
                        Education.degree.ilike(f'%{education}%'),
                        Education.institution.ilike(f'%{education}%'),
                        Education.field_of_study.ilike(f'%{education}%')
                    )
                )
            
            candidates = q.distinct().all()
            
            # Load relationships
            for candidate in candidates:
                _ = candidate.education
                _ = candidate.experience
                _ = candidate.skills
            
            return candidates
    
    @staticmethod
    def delete_candidate(candidate_id):
        """
        Delete candidate by ID
        
        Args:
            candidate_id (int): Candidate ID
            
        Returns:
            bool: True if deleted, False if not found
        """
        with get_db_session() as session:
            candidate = session.query(Candidate).filter(Candidate.id == candidate_id).first()
            if candidate:
                session.delete(candidate)
                session.commit()
                return True
            return False
