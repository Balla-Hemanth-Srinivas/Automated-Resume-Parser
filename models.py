from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Candidate(Base):
    """Candidate model to store basic information"""
    __tablename__ = 'candidates'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(200))
    email = Column(String(200))
    phone = Column(String(50))
    resume_text = Column(Text)
    file_name = Column(String(300))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    education = relationship('Education', back_populates='candidate', cascade='all, delete-orphan')
    experience = relationship('Experience', back_populates='candidate', cascade='all, delete-orphan')
    skills = relationship('Skill', back_populates='candidate', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert candidate to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'file_name': self.file_name,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'education': [edu.to_dict() for edu in self.education],
            'experience': [exp.to_dict() for exp in self.experience],
            'skills': [skill.to_dict() for skill in self.skills]
        }

class Education(Base):
    """Education model to store educational background"""
    __tablename__ = 'education'
    
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey('candidates.id'))
    degree = Column(String(200))
    institution = Column(String(300))
    year = Column(String(50))
    field_of_study = Column(String(200))
    
    # Relationship
    candidate = relationship('Candidate', back_populates='education')
    
    def to_dict(self):
        """Convert education to dictionary"""
        return {
            'id': self.id,
            'degree': self.degree,
            'institution': self.institution,
            'year': self.year,
            'field_of_study': self.field_of_study
        }

class Experience(Base):
    """Experience model to store work history"""
    __tablename__ = 'experience'
    
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey('candidates.id'))
    company = Column(String(300))
    position = Column(String(200))
    duration = Column(String(100))
    description = Column(Text)
    
    # Relationship
    candidate = relationship('Candidate', back_populates='experience')
    
    def to_dict(self):
        """Convert experience to dictionary"""
        return {
            'id': self.id,
            'company': self.company,
            'position': self.position,
            'duration': self.duration,
            'description': self.description
        }

class Skill(Base):
    """Skill model to store candidate skills"""
    __tablename__ = 'skills'
    
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey('candidates.id'))
    skill_name = Column(String(100))
    category = Column(String(100))  # e.g., 'programming', 'language', 'tool'
    
    # Relationship
    candidate = relationship('Candidate', back_populates='skills')
    
    def to_dict(self):
        """Convert skill to dictionary"""
        return {
            'id': self.id,
            'skill_name': self.skill_name,
            'category': self.category
        }
