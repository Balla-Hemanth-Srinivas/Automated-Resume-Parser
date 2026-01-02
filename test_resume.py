"""
Test script for resume parser functionality
"""

from utils.resume_parser import ResumeParser

# Sample resume text
sample_resume = """
John Doe
Email: john.doe@email.com
Phone: +1-234-567-8900

PROFESSIONAL SUMMARY
Experienced Software Engineer with 5+ years of expertise in Python, JavaScript, and cloud technologies.

SKILLS
- Programming Languages: Python, JavaScript, Java, C++
- Web Technologies: React, Node.js, Flask, Django
- Databases: PostgreSQL, MongoDB, MySQL
- Cloud: AWS, Docker, Kubernetes
- Tools: Git, Jenkins, JIRA

EDUCATION
Bachelor of Science in Computer Science
Stanford University
2015-2019

Master of Science in Software Engineering
MIT
2019-2021

EXPERIENCE
Senior Software Engineer
Google Inc.
Jan 2021 - Present
- Led development of cloud-based applications
- Implemented microservices architecture
- Mentored junior developers

Software Engineer
Microsoft Corporation
Jun 2019 - Dec 2020
- Developed web applications using React and Node.js
- Worked on database optimization
"""

def test_parser():
    """Test the resume parser"""
    print("=" * 60)
    print("RESUME PARSER TEST")
    print("=" * 60)
    
    # Initialize parser
    print("\n1. Initializing parser...")
    parser = ResumeParser()
    print("✓ Parser initialized successfully")
    
    # Parse resume
    print("\n2. Parsing sample resume...")
    result = parser.parse_resume(sample_resume)
    
    # Display results
    print("\n" + "=" * 60)
    print("PARSING RESULTS")
    print("=" * 60)
    
    print(f"\n📝 Name: {result['name']}")
    print(f"📧 Email: {result['email']}")
    print(f"📱 Phone: {result['phone']}")
    
    print(f"\n💼 Skills Found: {len(result['skills'])}")
    for skill in result['skills'][:10]:  # Show first 10
        print(f"  - {skill['skill_name']} ({skill['category']})")
    if len(result['skills']) > 10:
        print(f"  ... and {len(result['skills']) - 10} more")
    
    print(f"\n🎓 Education: {len(result['education'])} entries")
    for edu in result['education']:
        print(f"  - {edu['degree']}")
        if edu['institution']:
            print(f"    Institution: {edu['institution']}")
        if edu['year']:
            print(f"    Year: {edu['year']}")
    
    print(f"\n💼 Experience: {len(result['experience'])} entries")
    for exp in result['experience']:
        print(f"  - Duration: {exp['duration']}")
        if exp['description']:
            desc_preview = exp['description'][:100] + "..." if len(exp['description']) > 100 else exp['description']
            print(f"    {desc_preview}")
    
    print("\n" + "=" * 60)
    print("✓ TEST COMPLETED SUCCESSFULLY")
    print("=" * 60)

if __name__ == "__main__":
    test_parser()
