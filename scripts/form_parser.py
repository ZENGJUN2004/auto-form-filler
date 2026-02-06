#!/usr/bin/env python3
"""
Form Parser for Auto Form Filler

Parses different types of forms to identify fields and their structures.
"""

import re
from typing import Dict, List, Any, Optional

class FormParser:
    """Parses different types of forms to identify fields and their structures."""
    
    def __init__(self):
        self.field_patterns = {
            'name': [
                r'full.?name', r'first.?name', r'last.?name', r'middle.?name',
                r'given.?name', r'family.?name', r'surname', r'forename'
            ],
            'email': [
                r'email', r'email.?address'
            ],
            'phone': [
                r'phone', r'phone.?number', r'mobile', r'cell', r'telephone'
            ],
            'address': [
                r'address', r'street', r'city', r'state', r'zip', r'postal',
                r'country'
            ],
            'education': [
                r'school', r'college', r'university', r'institution',
                r'degree', r'major', r'minor', r'field.?of.?study',
                r'graduation', r'gpa'
            ],
            'experience': [
                r'company', r'employer', r'job', r'position', r'title',
                r'duties', r'responsibilities', r'achievements',
                r'start.?date', r'end.?date', r'employment'
            ],
            'skills': [
                r'skill', r'competency', r'ability', r'qualification',
                r'certification'
            ]
        }
    
    def parse_pdf_form(self, pdf_content: str) -> Dict[str, Any]:
        """Parse PDF form content to identify fields."""
        fields = {}
        # Simple PDF form parsing (in practice, use PyPDF2 or similar)
        lines = pdf_content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            field_info = self._identify_field(line)
            if field_info:
                field_name, field_type = field_info
                fields[field_name] = {'type': field_type, 'value': ''}
        
        return fields
    
    def parse_word_form(self, docx_content: str) -> Dict[str, Any]:
        """Parse Word form content to identify fields."""
        fields = {}
        # Simple Word form parsing (in practice, use python-docx)
        lines = docx_content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            field_info = self._identify_field(line)
            if field_info:
                field_name, field_type = field_info
                fields[field_name] = {'type': field_type, 'value': ''}
        
        return fields
    
    def parse_html_form(self, html_content: str) -> Dict[str, Any]:
        """Parse HTML form content to identify fields."""
        fields = {}
        # Simple HTML form parsing (in practice, use BeautifulSoup)
        
        # Extract input fields
        input_pattern = r'<input[^>]+name=["\']([^"\']+)["\'][^>]*>'
        input_matches = re.findall(input_pattern, html_content, re.IGNORECASE)
        
        for input_name in input_matches:
            field_info = self._identify_field(input_name)
            if field_info:
                field_name, field_type = field_info
                fields[field_name] = {'type': field_type, 'value': ''}
        
        # Extract textarea fields
        textarea_pattern = r'<textarea[^>]+name=["\']([^"\']+)["\'][^>]*>'
        textarea_matches = re.findall(textarea_pattern, html_content, re.IGNORECASE)
        
        for textarea_name in textarea_matches:
            field_info = self._identify_field(textarea_name)
            if field_info:
                field_name, field_type = field_info
                fields[field_name] = {'type': 'textarea', 'value': ''}
        
        return fields
    
    def parse_text_form(self, text_content: str) -> Dict[str, Any]:
        """Parse plain text form content to identify fields."""
        fields = {}
        lines = text_content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # Check for field patterns
            field_info = self._identify_field(line)
            if field_info:
                field_name, field_type = field_info
                fields[field_name] = {'type': field_type, 'value': ''}
        
        return fields
    
    def _identify_field(self, text: str) -> Optional[tuple]:
        """Identify field type from text."""
        text_lower = text.lower()
        
        # Clean text by removing placeholders
        clean_text = re.sub(r'\s*[:：]\s*[_-]+', '', text)
        clean_text = re.sub(r'\s*[:：]\s*\(.*?\)', '', clean_text)
        clean_text = re.sub(r'\s*[:：]\s*\[.*?\]', '', clean_text)
        clean_text = clean_text.strip()
        
        for field_type, patterns in self.field_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    return (clean_text, field_type)
        
        return None
    
    def create_structured_representation(self, form_content: str, form_type: str) -> Dict[str, Any]:
        """Create structured representation of form fields."""
        if form_type == 'pdf':
            fields = self.parse_pdf_form(form_content)
        elif form_type == 'word':
            fields = self.parse_word_form(form_content)
        elif form_type == 'html':
            fields = self.parse_html_form(form_content)
        elif form_type == 'text':
            fields = self.parse_text_form(form_content)
        else:
            raise ValueError(f"Unsupported form type: {form_type}")
        
        structured_form = {
            'fields': fields,
            'field_count': len(fields),
            'field_types': {}
        }
        
        # Count field types
        for field_name, field_info in fields.items():
            field_type = field_info['type']
            if field_type not in structured_form['field_types']:
                structured_form['field_types'][field_type] = 0
            structured_form['field_types'][field_type] += 1
        
        return structured_form

def main():
    """Main function for testing."""
    parser = FormParser()
    
    # Test PDF form parsing
    test_pdf = """
    Full Name: ____________
    Email Address: ____________
    Phone Number: ____________
    School Name: ____________
    Degree: ____________
    Graduation Date: ____________
    Company Name: ____________
    Job Title: ____________
    """
    
    print("=== Testing PDF Form Parsing ===")
    pdf_result = parser.create_structured_representation(test_pdf, 'pdf')
    print(f"Field count: {pdf_result['field_count']}")
    print(f"Field types: {pdf_result['field_types']}")
    print(f"Fields: {pdf_result['fields']}")
    
    # Test HTML form parsing
    test_html = """
    <form>
        <input type="text" name="fullName" placeholder="Full Name">
        <input type="email" name="email" placeholder="Email Address">
        <input type="tel" name="phone" placeholder="Phone Number">
        <textarea name="address" placeholder="Address"></textarea>
        <input type="text" name="school" placeholder="School Name">
        <input type="text" name="degree" placeholder="Degree">
        <input type="text" name="graduationDate" placeholder="Graduation Date">
        <input type="text" name="company" placeholder="Company Name">
        <input type="text" name="jobTitle" placeholder="Job Title">
    </form>
    """
    
    print("\n=== Testing HTML Form Parsing ===")
    html_result = parser.create_structured_representation(test_html, 'html')
    print(f"Field count: {html_result['field_count']}")
    print(f"Field types: {html_result['field_types']}")
    print(f"Fields: {html_result['fields']}")

if __name__ == "__main__":
    main()
