#!/usr/bin/env python3
"""
Data Mapper for Auto Form Filler

Maps resume data to form fields, handling field name variations and synonyms.
"""

import re
from typing import Dict, Any, List, Tuple

class DataMapper:
    """Maps resume data to form fields with confidence scoring."""
    
    def __init__(self):
        self.field_mappings = {
            'name': {
                'synonyms': ['full name', 'first name', 'last name', 'middle name', 'given name', 'family name', 'surname', 'forename'],
                'resume_path': ['personal', 'name']
            },
            'email': {
                'synonyms': ['email address', 'e-mail', 'mail'],
                'resume_path': ['personal', 'email']
            },
            'phone': {
                'synonyms': ['phone number', 'mobile', 'cell', 'telephone', 'contact number'],
                'resume_path': ['personal', 'phone']
            },
            'address': {
                'synonyms': ['street', 'city', 'state', 'zip', 'postal', 'country', 'location'],
                'resume_path': ['personal', 'address']
            },
            'linkedin': {
                'synonyms': ['linkedin profile', 'linkedin url'],
                'resume_path': ['personal', 'linkedin']
            },
            'education_institution': {
                'synonyms': ['school', 'college', 'university', 'institution', 'alma mater'],
                'resume_path': ['education', 0, 'institution']
            },
            'education_degree': {
                'synonyms': ['degree', 'diploma', 'certificate'],
                'resume_path': ['education', 0, 'degree']
            },
            'education_major': {
                'synonyms': ['major', 'field of study', 'area of study', 'concentration'],
                'resume_path': ['education', 0, 'major']
            },
            'education_graduation': {
                'synonyms': ['graduation date', 'graduation year', 'completion date'],
                'resume_path': ['education', 0, 'graduation_date']
            },
            'experience_company': {
                'synonyms': ['company', 'employer', 'organization', 'firm'],
                'resume_path': ['experience', 0, 'company']
            },
            'experience_position': {
                'synonyms': ['job title', 'position', 'role', 'title', 'job'],
                'resume_path': ['experience', 0, 'position']
            },
            'experience_dates': {
                'synonyms': ['employment dates', 'job dates', 'tenure'],
                'resume_path': ['experience', 0, 'dates']
            },
            'experience_responsibilities': {
                'synonyms': ['duties', 'responsibilities', 'tasks', 'functions'],
                'resume_path': ['experience', 0, 'responsibilities']
            },
            'skills': {
                'synonyms': ['skills', 'competencies', 'abilities', 'qualifications'],
                'resume_path': ['skills']
            },
            'certifications': {
                'synonyms': ['certifications', 'certificates', 'licenses', 'credentials'],
                'resume_path': ['certifications']
            }
        }
    
    def map_resume_to_form(self, resume_data: Dict[str, Any], form_fields: Dict[str, Any]) -> Dict[str, Any]:
        """Map resume data to form fields with confidence scores."""
        mapping_result = {
            'mappings': {},
            'unmapped_fields': [],
            'confidence_summary': {
                'high': 0,
                'medium': 0,
                'low': 0
            }
        }
        
        for field_name, field_info in form_fields.items():
            best_match = None
            highest_confidence = 0
            
            # Check each possible field mapping
            for mapped_field, mapping_info in self.field_mappings.items():
                confidence = self._calculate_confidence(field_name, mapped_field, mapping_info['synonyms'])
                
                if confidence > highest_confidence:
                    highest_confidence = confidence
                    best_match = mapped_field
            
            if best_match and highest_confidence > 0.3:
                # Extract data from resume using the mapped path
                field_value = self._extract_value_from_resume(resume_data, self.field_mappings[best_match]['resume_path'])
                
                if field_value:
                    confidence_level = self._get_confidence_level(highest_confidence)
                    mapping_result['mappings'][field_name] = {
                        'value': field_value,
                        'confidence': highest_confidence,
                        'confidence_level': confidence_level,
                        'source_field': best_match
                    }
                    mapping_result['confidence_summary'][confidence_level] += 1
                else:
                    mapping_result['unmapped_fields'].append(field_name)
            else:
                mapping_result['unmapped_fields'].append(field_name)
        
        return mapping_result
    
    def _calculate_confidence(self, field_name: str, mapped_field: str, synonyms: List[str]) -> float:
        """Calculate confidence score for field mapping."""
        field_lower = field_name.lower()
        score = 0.0
        
        # Check exact match
        if field_lower == mapped_field.lower():
            return 1.0
        
        # Check synonyms
        for synonym in synonyms:
            if synonym in field_lower:
                score = max(score, 0.8)
        
        # Check partial matches
        field_words = set(field_lower.split())
        mapped_words = set(mapped_field.lower().split())
        common_words = field_words.intersection(mapped_words)
        
        if common_words:
            partial_score = len(common_words) / max(len(field_words), len(mapped_words))
            score = max(score, partial_score * 0.7)
        
        # Check key terms
        key_terms = {
            'name': ['name', 'full'],
            'email': ['email', 'mail'],
            'phone': ['phone', 'mobile', 'cell', 'tel'],
            'address': ['address', 'street', 'city', 'state', 'zip'],
            'education': ['education', 'school', 'college', 'university', 'degree'],
            'experience': ['experience', 'job', 'company', 'employer', 'position'],
            'skills': ['skills', 'competencies'],
            'certifications': ['certifications', 'certificates']
        }
        
        for category, terms in key_terms.items():
            if any(term in field_lower for term in terms) and category in mapped_field.lower():
                score = max(score, 0.6)
        
        return score
    
    def _get_confidence_level(self, confidence: float) -> str:
        """Get confidence level based on score."""
        if confidence >= 0.8:
            return 'high'
        elif confidence >= 0.5:
            return 'medium'
        else:
            return 'low'
    
    def _extract_value_from_resume(self, resume_data: Dict[str, Any], path: List[Any]) -> Any:
        """Extract value from resume data using nested path."""
        current = resume_data
        
        try:
            for key in path:
                if isinstance(key, int):
                    # Handle list index
                    if isinstance(current, list) and len(current) > key:
                        current = current[key]
                    else:
                        return None
                else:
                    # Handle dictionary key
                    if isinstance(current, dict) and key in current:
                        current = current[key]
                    else:
                        return None
            return current
        except (TypeError, IndexError, KeyError):
            return None
    
    def refine_mappings(self, mapping_result: Dict[str, Any], user_feedback: Dict[str, Any] = None) -> Dict[str, Any]:
        """Refine mappings based on user feedback."""
        if user_feedback:
            for field_name, correct_value in user_feedback.items():
                if field_name in mapping_result['mappings']:
                    mapping_result['mappings'][field_name]['value'] = correct_value
                    mapping_result['mappings'][field_name]['confidence'] = 1.0
                    mapping_result['mappings'][field_name]['confidence_level'] = 'high'
                else:
                    mapping_result['mappings'][field_name] = {
                        'value': correct_value,
                        'confidence': 1.0,
                        'confidence_level': 'high',
                        'source_field': 'user_feedback'
                    }
                    if field_name in mapping_result['unmapped_fields']:
                        mapping_result['unmapped_fields'].remove(field_name)
        
        return mapping_result
    
    def generate_mapping_report(self, mapping_result: Dict[str, Any]) -> str:
        """Generate mapping report."""
        report = []
        report.append("=== Auto Form Filler Mapping Report ===")
        report.append(f"Total fields: {len(mapping_result['mappings']) + len(mapping_result['unmapped_fields'])}")
        report.append(f"Mapped fields: {len(mapping_result['mappings'])}")
        report.append(f"Unmapped fields: {len(mapping_result['unmapped_fields'])}")
        report.append(f"\nConfidence breakdown:")
        report.append(f"High confidence: {mapping_result['confidence_summary']['high']}")
        report.append(f"Medium confidence: {mapping_result['confidence_summary']['medium']}")
        report.append(f"Low confidence: {mapping_result['confidence_summary']['low']}")
        
        if mapping_result['mappings']:
            report.append("\nMapped fields:")
            for field_name, mapping_info in mapping_result['mappings'].items():
                report.append(f"  - {field_name}: {mapping_info['value']} (Confidence: {mapping_info['confidence_level']})")
        
        if mapping_result['unmapped_fields']:
            report.append("\nUnmapped fields:")
            for field_name in mapping_result['unmapped_fields']:
                report.append(f"  - {field_name}")
        
        return '\n'.join(report)
    
    def handle_special_cases(self, form_fields: Dict[str, Any], resume_data: Dict[str, Any]) -> Dict[str, Any]:
        """Handle special field mapping cases."""
        special_mappings = {}
        
        # Handle full name splitting if needed
        for field_name in form_fields:
            field_lower = field_name.lower()
            
            # Split full name into first and last name if needed
            if 'first name' in field_lower or 'given name' in field_lower:
                full_name = self._extract_value_from_resume(resume_data, ['personal', 'name'])
                if full_name:
                    name_parts = full_name.split()
                    if name_parts:
                        special_mappings[field_name] = name_parts[0]
            
            elif 'last name' in field_lower or 'family name' in field_lower:
                full_name = self._extract_value_from_resume(resume_data, ['personal', 'name'])
                if full_name:
                    name_parts = full_name.split()
                    if len(name_parts) > 1:
                        special_mappings[field_name] = name_parts[-1]
            
            # Handle address components if needed
            elif 'city' in field_lower:
                address = self._extract_value_from_resume(resume_data, ['personal', 'address'])
                if address:
                    # Simple city extraction from address
                    city_match = re.search(r',\s*([^,]+),\s*[A-Z]{2}\s+\d{5}', address)
                    if city_match:
                        special_mappings[field_name] = city_match.group(1)
            
            elif 'state' in field_lower:
                address = self._extract_value_from_resume(resume_data, ['personal', 'address'])
                if address:
                    # Simple state extraction from address
                    state_match = re.search(r',\s*[A-Z]{2}\s+\d{5}', address)
                    if state_match:
                        state = state_match.group(0).strip().split()[0].strip(',')
                        special_mappings[field_name] = state
            
            elif 'zip' in field_lower or 'postal' in field_lower:
                address = self._extract_value_from_resume(resume_data, ['personal', 'address'])
                if address:
                    # Simple zip code extraction from address
                    zip_match = re.search(r'\d{5}(-\d{4})?', address)
                    if zip_match:
                        special_mappings[field_name] = zip_match.group(0)
        
        return special_mappings

def main():
    """Main function for testing."""
    mapper = DataMapper()
    
    # Test resume data
    test_resume = {
        'personal': {
            'name': 'John Doe',
            'email': 'john.doe@example.com',
            'phone': '(555) 123-4567',
            'address': '123 Main St, City, ST 12345',
            'linkedin': 'linkedin.com/in/johndoe'
        },
        'education': [
            {
                'institution': 'University of Example',
                'degree': 'Bachelor of Science',
                'major': 'Computer Science',
                'graduation_date': 'May 2020'
            }
        ],
        'experience': [
            {
                'company': 'Tech Company Inc.',
                'position': 'Software Engineer',
                'dates': 'June 2020 - Present',
                'responsibilities': ['Developed web applications', 'Collaborated with cross-functional teams']
            }
        ],
        'skills': ['Python', 'JavaScript', 'React', 'Node.js'],
        'certifications': ['AWS Certified Solutions Architect']
    }
    
    # Test form fields
    test_form = {
        'Full Name': {'type': 'text', 'value': ''},
        'Email Address': {'type': 'email', 'value': ''},
        'Phone Number': {'type': 'tel', 'value': ''},
        'Address': {'type': 'text', 'value': ''},
        'School Name': {'type': 'text', 'value': ''},
        'Degree Earned': {'type': 'text', 'value': ''},
        'Major': {'type': 'text', 'value': ''},
        'Graduation Date': {'type': 'text', 'value': ''},
        'Company Name': {'type': 'text', 'value': ''},
        'Job Title': {'type': 'text', 'value': ''},
        'Skills': {'type': 'text', 'value': ''}
    }
    
    print("=== Testing Data Mapping ===")
    result = mapper.map_resume_to_form(test_resume, test_form)
    report = mapper.generate_mapping_report(result)
    print(report)
    
    # Test special cases
    print("\n=== Testing Special Cases ===")
    special_form = {
        'First Name': {'type': 'text', 'value': ''},
        'Last Name': {'type': 'text', 'value': ''},
        'City': {'type': 'text', 'value': ''},
        'State': {'type': 'text', 'value': ''},
        'ZIP Code': {'type': 'text', 'value': ''}
    }
    
    special_mappings = mapper.handle_special_cases(special_form, test_resume)
    print(f"Special mappings: {special_mappings}")

if __name__ == "__main__":
    main()