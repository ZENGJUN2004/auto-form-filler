#!/usr/bin/env python3
"""
Resume Analyzer for Auto Form Filler

Extracts structured data from resumes in various formats.
"""

import re
from typing import Dict, List, Any, Optional

class ResumeAnalyzer:
    """Extracts structured data from resumes in various formats."""
    
    def __init__(self):
        self.section_patterns = {
            'personal': [
                r'contact.?information', r'personal.?details', r'about.?me',
                r'contact', r'personal'
            ],
            'education': [
                r'education', r'academic.?background', r'educational.?history',
                r'education.?background'
            ],
            'experience': [
                r'experience', r'work.?history', r'professional.?experience',
                r'employment.?history', r'work'
            ],
            'skills': [
                r'skills', r'technical.?skills', r'core.?competencies',
                r'skills.?and.?abilities', r'competencies'
            ],
            'projects': [
                r'projects', r'project.?experience', r'portfolio'
            ],
            'certifications': [
                r'certifications', r'certificates', r'licenses'
            ]
        }
    
    def analyze_resume(self, resume_content: str, resume_format: str = 'text') -> Dict[str, Any]:
        """Analyze resume content to extract structured data."""
        if resume_format == 'pdf':
            return self._analyze_pdf_resume(resume_content)
        elif resume_format == 'word':
            return self._analyze_word_resume(resume_content)
        elif resume_format == 'text':
            return self._analyze_text_resume(resume_content)
        else:
            raise ValueError(f"Unsupported resume format: {resume_format}")
    
    def _analyze_text_resume(self, resume_content: str) -> Dict[str, Any]:
        """Analyze plain text resume."""
        resume_data = {
            'personal': {
                'name': '',
                'email': '',
                'phone': '',
                'address': '',
                'linkedin': ''
            },
            'education': [],
            'experience': [],
            'skills': [],
            'projects': [],
            'certifications': []
        }
        
        lines = resume_content.split('\n')
        current_section = None
        
        for i, line in enumerate(lines):
            line = line.strip()
            if not line:
                continue
            
            # Check for section headers
            section = self._identify_section(line)
            if section:
                current_section = section
                continue
            
            # Process based on current section
            if current_section == 'personal':
                self._extract_personal_info(line, resume_data['personal'])
            elif current_section == 'education':
                self._extract_education_info(line, resume_data['education'])
            elif current_section == 'experience':
                self._extract_experience_info(line, resume_data['experience'])
            elif current_section == 'skills':
                self._extract_skills_info(line, resume_data['skills'])
            elif current_section == 'projects':
                self._extract_projects_info(line, resume_data['projects'])
            elif current_section == 'certifications':
                self._extract_certifications_info(line, resume_data['certifications'])
            else:
                # Try to extract personal info from header
                self._extract_personal_info(line, resume_data['personal'])
        
        return resume_data
    
    def _analyze_pdf_resume(self, resume_content: str) -> Dict[str, Any]:
        """Analyze PDF resume (simplified)."""
        # In practice, use PyPDF2 or similar for actual PDF parsing
        return self._analyze_text_resume(resume_content)
    
    def _analyze_word_resume(self, resume_content: str) -> Dict[str, Any]:
        """Analyze Word resume (simplified)."""
        # In practice, use python-docx for actual Word parsing
        return self._analyze_text_resume(resume_content)
    
    def _identify_section(self, text: str) -> Optional[str]:
        """Identify resume section from text."""
        text_lower = text.lower()
        
        for section, patterns in self.section_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    return section
        
        return None
    
    def _extract_personal_info(self, text: str, personal_data: Dict[str, str]):
        """Extract personal information from text."""
        # Extract email
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        email_match = re.search(email_pattern, text)
        if email_match:
            personal_data['email'] = email_match.group(0)
            return
        
        # Extract phone
        phone_pattern = r'\b(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}\b'
        phone_match = re.search(phone_pattern, text)
        if phone_match:
            personal_data['phone'] = phone_match.group(0)
            return
        
        # Extract LinkedIn
        linkedin_pattern = r'linkedin\.com/[\w-]+'
        linkedin_match = re.search(linkedin_pattern, text, re.IGNORECASE)
        if linkedin_match:
            personal_data['linkedin'] = linkedin_match.group(0)
            return
        
        # Extract address (simple)
        address_pattern = r'\d+\s+[\w\s]+(?:St|Ave|Rd|Blvd|Ln|Dr),\s+[\w\s]+,\s+[A-Z]{2}\s+\d{5}'
        address_match = re.search(address_pattern, text)
        if address_match:
            personal_data['address'] = address_match.group(0)
            return
        
        # Extract name (simple - assume first line if no section)
        if not personal_data['name'] and len(text.split()) >= 2:
            personal_data['name'] = text
    
    def _extract_education_info(self, text: str, education_data: List[Dict[str, Any]]):
        """Extract education information from text."""
        # Simple education extraction
        if any(keyword in text.lower() for keyword in ['university', 'college', 'school', 'institution']):
            education_entry = {
                'institution': text,
                'degree': '',
                'major': '',
                'graduation_date': ''
            }
            education_data.append(education_entry)
        elif education_data:
            # Add details to last education entry
            last_entry = education_data[-1]
            if 'degree' not in last_entry or not last_entry['degree']:
                if 'degree' in text.lower() or any(deg in text.lower() for deg in ['ba', 'bs', 'ma', 'ms', 'phd']):
                    last_entry['degree'] = text
            elif 'graduation' in text.lower() or 'date' in text.lower():
                last_entry['graduation_date'] = text
            elif 'major' in text.lower() or 'field' in text.lower():
                last_entry['major'] = text
    
    def _extract_experience_info(self, text: str, experience_data: List[Dict[str, Any]]):
        """Extract work experience information from text."""
        # Simple experience extraction
        if any(keyword in text.lower() for keyword in ['company', 'employer', 'inc', 'llc', 'co']):
            experience_entry = {
                'company': text,
                'position': '',
                'dates': '',
                'responsibilities': []
            }
            experience_data.append(experience_entry)
        elif experience_data:
            # Add details to last experience entry
            last_entry = experience_data[-1]
            if 'position' not in last_entry or not last_entry['position']:
                last_entry['position'] = text
            elif any(keyword in text.lower() for keyword in ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']):
                last_entry['dates'] = text
            else:
                last_entry['responsibilities'].append(text)
    
    def _extract_skills_info(self, text: str, skills_data: List[str]):
        """Extract skills information from text."""
        # Split skills if comma-separated
        if ',' in text:
            skills = [skill.strip() for skill in text.split(',')]
            skills_data.extend(skills)
        else:
            skills_data.append(text)
    
    def _extract_projects_info(self, text: str, projects_data: List[Dict[str, Any]]):
        """Extract projects information from text."""
        projects_data.append({'name': text, 'description': ''})
    
    def _extract_certifications_info(self, text: str, certifications_data: List[str]):
        """Extract certifications information from text."""
        certifications_data.append(text)
    
    def create_comprehensive_profile(self, resume_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive profile from extracted resume data."""
        profile = {
            'personal': resume_data['personal'],
            'education': self._normalize_education(resume_data['education']),
            'experience': self._normalize_experience(resume_data['experience']),
            'skills': self._normalize_skills(resume_data['skills']),
            'projects': resume_data['projects'],
            'certifications': resume_data['certifications'],
            'summary': self._generate_summary(resume_data)
        }
        
        return profile
    
    def _normalize_education(self, education_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Normalize education entries."""
        normalized = []
        for edu in education_list:
            normalized_edu = {
                'institution': edu.get('institution', ''),
                'degree': edu.get('degree', ''),
                'major': edu.get('major', ''),
                'graduation_date': edu.get('graduation_date', ''),
                'gpa': ''
            }
            normalized.append(normalized_edu)
        return normalized
    
    def _normalize_experience(self, experience_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Normalize experience entries."""
        normalized = []
        for exp in experience_list:
            normalized_exp = {
                'company': exp.get('company', ''),
                'position': exp.get('position', ''),
                'dates': exp.get('dates', ''),
                'responsibilities': exp.get('responsibilities', [])
            }
            normalized.append(normalized_exp)
        return normalized
    
    def _normalize_skills(self, skills_list: List[str]) -> List[str]:
        """Normalize skills list."""
        # Remove duplicates and empty entries
        normalized = []
        seen = set()
        for skill in skills_list:
            skill = skill.strip()
            if skill and skill not in seen:
                normalized.append(skill)
                seen.add(skill)
        return normalized
    
    def _generate_summary(self, resume_data: Dict[str, Any]) -> str:
        """Generate resume summary."""
        summary = []
        
        # Add experience summary
        if resume_data['experience']:
            exp_count = len(resume_data['experience'])
            summary.append(f"{exp_count} years of professional experience")
        
        # Add education summary
        if resume_data['education']:
            highest_edu = resume_data['education'][0]['degree'] or "Educated"
            summary.append(f"{highest_edu}")
        
        # Add skills summary
        if resume_data['skills']:
            skill_count = len(resume_data['skills'])
            summary.append(f"{skill_count}+ skills")
        
        return ", ".join(summary)

def main():
    """Main function for testing."""
    analyzer = ResumeAnalyzer()
    
    # Test resume analysis
    test_resume = """
    John Doe
    123 Main St, City, ST 12345
    john.doe@example.com
    (555) 123-4567
    linkedin.com/in/johndoe
    
    Education
    University of Example
    Bachelor of Science in Computer Science
    Graduation Date: May 2020
    GPA: 3.8
    
    Experience
    Tech Company Inc.
    Software Engineer
    June 2020 - Present
    - Developed web applications using React and Node.js
    - Collaborated with cross-functional teams
    - Implemented CI/CD pipelines
    
    Skills
    Python, JavaScript, React, Node.js, AWS, Git, Docker
    
    Certifications
    AWS Certified Solutions Architect
    Google Cloud Professional Developer
    """
    
    print("=== Testing Resume Analysis ===")
    resume_data = analyzer.analyze_resume(test_resume)
    profile = analyzer.create_comprehensive_profile(resume_data)
    
    print("Personal Info:")
    print(f"  Name: {profile['personal']['name']}")
    print(f"  Email: {profile['personal']['email']}")
    print(f"  Phone: {profile['personal']['phone']}")
    print(f"  Address: {profile['personal']['address']}")
    
    print("\nEducation:")
    for edu in profile['education']:
        print(f"  Institution: {edu['institution']}")
        print(f"  Degree: {edu['degree']}")
        print(f"  Graduation Date: {edu['graduation_date']}")
    
    print("\nExperience:")
    for exp in profile['experience']:
        print(f"  Company: {exp['company']}")
        print(f"  Position: {exp['position']}")
        print(f"  Dates: {exp['dates']}")
        print(f"  Responsibilities: {', '.join(exp['responsibilities'])}")
    
    print("\nSkills:")
    print(f"  {', '.join(profile['skills'])}")
    
    print("\nSummary:")
    print(f"  {profile['summary']}")

if __name__ == "__main__":
    main()
